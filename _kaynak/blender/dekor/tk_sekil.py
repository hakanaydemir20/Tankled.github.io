"""Tankled 3D dekor: sekil kutuphanesi (yalniz numpy).
Birim cm; x = sag, y = yukari, z = on (izleyiciye dogru). Sekiller uzaklik alani (SDF) olarak yazilir."""
import numpy as np

F = np.float32
_r = np.random.default_rng(7)
_PERM = np.tile(_r.permutation(256), 3).astype(np.int32)
_G = _r.normal(size=(256, 3)); _G = (_G / np.linalg.norm(_G, axis=1, keepdims=True)).astype(F)


def v(*a):
    return np.array(a, dtype=F)


def gurultu(p, tohum=0):
    """Gradyan gurultusu, yaklasik [-1, 1]."""
    p = p + F(tohum * 17.31)
    i = np.floor(p).astype(np.int32); f = (p - i).astype(F); i &= 255
    u = f * f * f * (f * (f * 6 - 15) + 10)
    s = np.zeros(len(p), F)
    for dx in (0, 1):
        wx = u[:, 0] if dx else 1 - u[:, 0]
        a = _PERM[i[:, 0] + dx]
        for dy in (0, 1):
            wy = u[:, 1] if dy else 1 - u[:, 1]
            b = _PERM[a + ((i[:, 1] + dy) & 255)]
            for dz in (0, 1):
                wz = u[:, 2] if dz else 1 - u[:, 2]
                g = _G[_PERM[b + ((i[:, 2] + dz) & 255)]]
                s += wx * wy * wz * (g[:, 0] * (f[:, 0] - dx) + g[:, 1] * (f[:, 1] - dy) + g[:, 2] * (f[:, 2] - dz))
    return s * F(1.6)


def fbm(p, oktav=4, tohum=0, kazanc=.5):
    s, a, f = 0, .5, 1.0
    for k in range(oktav):
        s = s + a * gurultu(p * F(f), tohum + k * 3); a *= kazanc; f *= 2.03
    return s


def sirt(p, oktav=4, tohum=0):
    """Keskin sirtli gurultu [0, 1]; 1 = sirt."""
    s, a, f, top = 0, .5, 1.0, 0
    for k in range(oktav):
        s = s + a * (1 - np.abs(gurultu(p * F(f), tohum + k * 5))) ** 2; top += a; a *= .5; f *= 2.1
    return s / top


def hucre(p, tohum=0):
    """Worley: en yakin iki noktaya uzaklik (f1, f2)."""
    i = np.floor(p).astype(np.int32); f = (p - i).astype(F)
    f1 = np.full(len(p), 9, F); f2 = f1.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                h = _PERM[(_PERM[(_PERM[(i[:, 0] + dx + tohum) & 255] + i[:, 1] + dy) & 255] + i[:, 2] + dz) & 255]
                o = _G[h] * F(.5) + F(.5)
                q = np.stack([dx + o[:, 0] - f[:, 0], dy + o[:, 1] - f[:, 1], dz + o[:, 2] - f[:, 2]], 1)
                d = np.sqrt((q * q).sum(1))
                yeni = d < f1
                f2 = np.where(yeni, f1, np.minimum(f2, d)); f1 = np.where(yeni, d, f1)
    return f1, f2


def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * F(.25)


def smax(a, b, k):
    return -smin(-a, -b, k)


def elips(p, c, r, don=0.0):
    q = p - v(*c)
    if don:
        co, si = np.cos(don), np.sin(don)
        q = np.stack([q[:, 0] * co + q[:, 1] * si, -q[:, 0] * si + q[:, 1] * co, q[:, 2]], 1).astype(F)
    r = v(*r)
    k0 = np.sqrt(((q / r) ** 2).sum(1)); k1 = np.sqrt(((q / (r * r)) ** 2).sum(1)) + F(1e-6)
    return k0 * (k0 - 1) / k1


def egri(noktalar, yaricaplar, n=5):
    """Catmull-Rom ile yumusatilmis cizgi; (nokta, yaricap) dizisi dondurur."""
    P = np.array(noktalar, float); R = np.array(yaricaplar, float)
    if len(R) != len(P):
        R = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(R)), R)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    ps, rs = [], []
    for i in range(len(P) - 1):
        a, b, c, d = Q[i:i + 4]
        for t in np.linspace(0, 1, n, endpoint=False):
            ps.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            rs.append(R[i] + (R[i + 1] - R[i]) * t)
    ps.append(P[-1]); rs.append(R[-1])
    return np.array(ps, F), np.array(rs, F)


class Ahsap:
    """Birbirine kaynamis dallar. Lif oluklari her dalin kendi yonunu izler."""

    def __init__(self, kaynak=1.0, oluk=.16, sik=2.2, boyuna=.16, tohum=0):
        self.d, self.k, self.oluk, self.sik, self.boyuna, self.tohum = [], kaynak, oluk, sik, boyuna, tohum
        self.delik, self.ek = [], []

    def dal(self, noktalar, yaricap, n=5):
        ps, rs = egri(noktalar, yaricap, n)
        boy = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(ps, axis=0), axis=1))])
        self.d.append((ps, rs, boy.astype(F), len(self.d)))
        return self

    def delik_ac(self, c, r, don=0.0, k=.8):
        self.delik.append((c, r, don, k)); return self

    def alan(self, p, ince=True):
        n = len(p); d = np.full(n, 99, F); sw = np.full(n, 1e-9, F); sg = np.zeros(n, F)
        for ps, rs, boy, no in self.d:
            alt, ust = ps.min(0) - rs.max() - 1.6, ps.max(0) + rs.max() + 1.6
            m = np.nonzero(((p > alt) & (p < ust)).all(1))[0]
            if not len(m):
                continue
            q = p[m]; en = np.full(len(m), 99, F); s = np.zeros(len(m), F); yan = np.zeros((len(m), 3), F); ryk = np.ones(len(m), F)
            for i in range(len(ps) - 1):
                ab = ps[i + 1] - ps[i]; L2 = float(ab @ ab) + 1e-9
                t = np.clip((q - ps[i]) @ ab / F(L2), 0, 1); w = q - ps[i] - t[:, None] * ab
                u = np.sqrt((w * w).sum(1)); r = rs[i] + (rs[i + 1] - rs[i]) * t; e = u - r
                y = e < en
                en = np.where(y, e, en); s = np.where(y, boy[i] + t * (boy[i + 1] - boy[i]), s)
                yan = np.where(y[:, None], w / (u[:, None] + F(1e-5)), yan); ryk = np.where(y, r, ryk)
            d[m] = smin(d[m], en, F(self.k) * np.clip(ryk * F(1.1), F(.25), 1))
            if ince:
                yakin = np.nonzero(en < 1.2)[0]
                if len(yakin):
                    c = F(self.sik) * np.sqrt(np.clip(ryk[yakin], .15, 4))[:, None]; sy = s[yakin]
                    # lifler dal boyunca hafifce burulur
                    a = s[yakin] * F(.12) + no; co, si = np.cos(a), np.sin(a); y3 = yan[yakin]
                    b = np.stack([y3[:, 0] * co - y3[:, 1] * si, y3[:, 0] * si + y3[:, 1] * co, y3[:, 2]], 1).astype(F) * c
                    b += gurultu(q[yakin] * F(.3), 77)[:, None] * F(.16)
                    def lif(kat, boyuna, t):                                          # lif boyunca uzun, enine sik
                        return (1 - np.abs(gurultu((b * F(kat) + np.stack([sy * F(boyuna), sy * F(boyuna * .6), sy * F(boyuna * .8)], 1)).astype(F), self.tohum + no + t))) ** 2
                    g = F(.5) * lif(1, self.boyuna, 0) + F(.32) * lif(2.6, self.boyuna * 1.5, 40) + F(.18) * lif(6, self.boyuna * 2.2, 80)
                    w = np.exp(-np.clip(en[yakin], -1.5, 3) / F(.35)); sw[m[yakin]] += w; sg[m[yakin]] += w * g
        g = sg / sw
        for c, r, don, k in self.delik:
            d = smax(d, -elips(p, c, r, don), F(k))
        for f in self.ek:
            d = f(p, d)
        if ince:
            d = d - (g - F(.62)) * F(self.oluk) * 2 - fbm(p * F(.4), 2, self.tohum) * F(self.oluk) * F(1.2)
        return d, g


def cokyuz(p, merkez, boyut, r, n=11, dik=.35, k=.12):
    """Yontulmus gorunumlu disbukey kaya parcasi: rastgele duzlemlerin kesisimi."""
    q = (p - v(*merkez)) / v(*boyut); d = None; olcek = F(min(boyut))
    for i in range(n):
        a = 2 * np.pi * (i + r.random() * .7) / n
        y = r.uniform(-dik, dik); nrm = v(np.cos(a) * np.sqrt(1 - y * y), y, np.sin(a) * np.sqrt(1 - y * y))
        e = q @ nrm - F(r.uniform(.78, 1.0))
        d = e if d is None else smax(d, e, F(k))
    for y in (1, -1):
        nrm = v(r.uniform(-.25, .25), y, r.uniform(-.25, .25)); nrm /= np.linalg.norm(nrm)
        d = smax(d, q @ nrm - F(r.uniform(.85, 1)), F(k))
    return d * olcek
