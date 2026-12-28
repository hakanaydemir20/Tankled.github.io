"""Akvaryum taslari ve kokleri (genel turler). Kullanim dekorlar.py ile ayni; cikti: tas-*.glb, odun-*.glb
Boylar 'birim' olcudedir; sayfa akvaryuma gore olceklendirir (taslar ~10 cm, kokler ~30 cm)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tk_sekil import *
from tk_uret import uret, dogrusal
from dekorlar import karis, ahsap_renk, kok_ayak


def bukum(p, sik, guc, t=0): return p + np.stack([fbm(p * F(sik), 2, t + 1), fbm(p * F(sik), 2, t + 2), fbm(p * F(sik), 2, t + 3)], 1).astype(F) * F(guc)
def germe(p, x, y, z): return (p * v(x, y, z)).astype(F)


def kayac(parca, tohum, ince_f, renk, kutu, zemin=-.8, bk=(.35, .5), kay=.25, dik=.45, yuz=11, kose=.06):
    """parca: [(merkez, boyut)] disbukey bloklar; ince_f(p, d) -> (d, g)."""
    def alan(p, ince=True):
        r = np.random.default_rng(tohum); q = bukum(p, *bk, tohum); d = np.full(len(p), 99, F)
        for c, b in parca: d = smin(d, cokyuz(q, c, b, r, yuz, dik, kose), F(kay))
        g = np.zeros(len(p), F)
        if ince: d, g = ince_f(p, d)
        return smax(d, F(zemin) - p[:, 1], F(.25)), g
    return alan, kutu, renk


def seiryu():
    def ince(p, d):
        g = sirt(bukum(germe(p, .42, .34, .42), 1.2, .35), 4, 3); yiv = np.clip((g - .72) * 4, 0, 1)      # keskin yivler
        ka = np.abs(gurultu(p * F(.9), 8))
        return d + yiv * F(.42) - ka * F(.35) - fbm(p * F(2.4), 3, 5) * F(.16), g
    K, O, A, B = dogrusal(['#2b3135', '#5f6c74', '#8d999f', '#d5dad8'])
    def renk(p, n, g):
        c = karis(O, K, (g - .62) * 3.4); c = karis(c, A, np.clip(fbm(p * F(.8), 4, 2) * 1.6 + n[:, 1] * .25, 0, .8)); q = bukum(p, .5, .6, 9)
        dam = np.clip(1 - np.abs(gurultu(q * F(.55), 21)) * 26, 0, 1) * np.clip(fbm(p * F(.35), 2, 12) * 3 + .6, 0, 1); return karis(c, B, dam * .9)
    a, k, r = kayac([((0, 3.2, 0), (4.4, 4.4, 3.4)), ((-2.6, 1.6, 1.2), (3.2, 2.9, 2.6)), ((2.8, 1.8, -.4), (2.9, 3.3, 2.8)), ((.8, 5.6, -.6), (2.0, 3.0, 1.7)), ((3.4, .4, 1.8), (2, 1.7, 1.7))], 4, ince, renk, ((-7, -1.2, -5), (7, 9.8, 5)), bk=(.3, .7))
    return [('seiryu', a, k, r)], dict(ucgen=7000, adim=.085, puruz=.85)


def ejderha():
    def ince(p, d):
        q = bukum(p, .5, .5, 3); f1, f2 = hucre(q * F(.62), 3); oy = np.clip(1 - f1 / .52, 0, 1) ** .7; f3, _ = hucre(q * F(1.7), 9); oy2 = np.clip(1 - f3 / .45, 0, 1); g = np.maximum(oy, oy2 * F(.7))
        return d + oy * F(.95) + oy2 * F(.2) - fbm(p * F(1.8), 4, 5) * F(.22), g
    K, O, A, L = dogrusal(['#3b2816', '#94704a', '#c6a57a', '#7b8a63'])
    def renk(p, n, g): c = karis(O, K, g * 1.5); c = karis(c, A, np.clip(fbm(p * F(.9), 4, 2) * 1.7 + .1, 0, .85) * (1 - np.clip(g * 2, 0, 1))); return karis(c, L, np.clip(fbm(p * F(.4), 3, 8) * 1.2 - .1, 0, .3))
    a, k, r = kayac([((0, 2.6, 0), (4.8, 3.6, 3.6)), ((-3, 1.4, .8), (3, 2.5, 2.8)), ((3.2, 1.6, .2), (3, 2.9, 2.6)), ((-.8, 4.6, -.6), (2.7, 2.5, 2.2))], 9, ince, renk, ((-7.4, -1.2, -5), (7.4, 8.4, 5)), kose=.3, kay=1.0)
    return [('ejderha', a, k, r)], dict(ucgen=8000, adim=.085, puruz=.95)


def lav():
    def ince(p, d):
        f1, _ = hucre(p * F(1.5), 2); f2, _ = hucre(bukum(p, 1, .2) * F(3.4), 7); a, b = np.clip(1 - f1 / .42, 0, 1), np.clip(1 - f2 / .48, 0, 1); g = np.maximum(a, b)
        return d + a * F(.42) + b * F(.17) - fbm(p * F(.7), 3, 5) * F(.5), g
    K, O, A = dogrusal(['#1a0d0a', '#5a2a20', '#94523c'])
    def renk(p, n, g): c = karis(O, K, g * 1.5); return karis(c, A, np.clip(fbm(p * F(.7), 4, 2) * 1.5 + .05, 0, .7) * (1 - np.clip(g * 1.6, 0, 1)))
    a, k, r = kayac([((0, 2.6, 0), (4.4, 3.6, 3.5)), ((2.6, 1.4, 1), (2.9, 2.5, 2.6)), ((-2.8, 1.6, -.6), (2.9, 2.7, 2.6))], 14, ince, renk, ((-7, -1.2, -5), (7, 7.6, 5)), kose=.35, kay=1.2)
    return [('lav-tasi', a, k, r)], dict(ucgen=7000, adim=.08, puruz=1)


def kayrak():
    par = [((0, .5, 0), (6.4, .6, 4.4)), ((.7, 1.5, -.3), (5.6, .5, 3.9)), ((-.6, 2.4, -.2), (4.8, .5, 3.4)), ((.5, 3.2, -.6), (3.9, .45, 2.8)), ((-.2, 3.95, -.5), (2.9, .4, 2.1))]
    def ince(p, d):
        y = p[:, 1] + fbm(p * F(.3), 2, 4) * F(.35); g = (1 - np.abs(gurultu(np.stack([p[:, 0] * F(.1), y * F(3.2), p[:, 2] * F(.1)], 1).astype(F), 6))) ** 5
        return d + g * F(.13) - fbm(p * F(1.4), 4, 5) * F(.1), g
    K, O, A = dogrusal(['#1c2024', '#474e55', '#7c858c'])
    def renk(p, n, g): c = karis(O, K, g * .9); return karis(c, A, np.clip(fbm(germe(p, .7, 2.4, .7), 4, 2) * 1.6, 0, .6)) * (1 + fbm(p * F(.3), 2, 4) * F(.4))[:, None]
    a, k, r = kayac(par, 6, ince, renk, ((-8, -.8, -6), (8, 5.2, 6)), zemin=-.4, bk=(.35, .25), kay=.06, dik=.2, yuz=10, kose=.04)
    return [('kayrak', a, k, r)], dict(ucgen=6500, adim=.085, puruz=.8)


def pagoda():
    par = [((0, 1.6, 0), (4.8, 2.4, 3.6)), ((-.5, 4.2, -.2), (3.9, 2.0, 3.0)), ((.6, 6.6, -.3), (3.0, 1.9, 2.4)), ((0, 8.6, -.2), (2.1, 1.5, 1.8)), ((3.4, 1.1, .9), (2.2, 2.1, 2.2)), ((-3.4, 2.2, .8), (1.9, 2.4, 1.9))]
    def ince(p, d):
        y = p[:, 1] + fbm(p * F(.22), 2, 4) * F(1.1); s = np.stack([p[:, 0] * F(.1), y * F(1.25), p[:, 2] * F(.1)], 1).astype(F); g = (1 - np.abs(gurultu(s, 6))) ** 3; g2 = (1 - np.abs(gurultu(s * v(2, 2.8, 2), 12))) ** 5
        return d + g * F(.62) + g2 * F(.16) - fbm(p * F(1.1), 4, 5) * F(.24), np.maximum(g, g2 * F(.6))
    K, O, A = dogrusal(['#2f2820', '#7d7262', '#b8ab95'])
    def renk(p, n, g):
        c = karis(O, K, (g - .25) * 1.5); y = p[:, 1] + fbm(p * F(.22), 2, 4) * F(1.1); bant = np.clip(gurultu(np.stack([p[:, 0] * F(.05), y * F(.8), p[:, 2] * F(.05)], 1).astype(F), 30) * 1.6 + .3, 0, 1); return karis(c, A, bant * .6 * (1 - np.clip(g, 0, 1)))
    a, k, r = kayac(par, 2, ince, renk, ((-7, -1.2, -5), (7, 11, 5)), bk=(.3, .4), kose=.09)
    return [('pagoda', a, k, r)], dict(ucgen=8000, adim=.09, puruz=.92)


def taslasmis():
    par = [((0, 2.1, 0), (7.6, 2.6, 2.5)), ((-3.6, 1.7, .5), (4.2, 2.2, 2.3)), ((4.4, 1.4, -.3), (3.4, 1.8, 2))]
    def ince(p, d):
        q = np.stack([p[:, 0] * F(.12), p[:, 1] * F(1.3), p[:, 2] * F(1.3)], 1).astype(F); q += gurultu(p * F(.4), 3)[:, None] * F(.35); g = .6 * (1 - np.abs(gurultu(q, 6))) ** 3 + .4 * (1 - np.abs(gurultu(q * v(2, 2.7, 2.7), 12))) ** 3
        return d + (g - .3).astype(F) * F(.5) - fbm(p * F(.9), 3, 5) * F(.18), g.astype(F)
    K, O, A, B = dogrusal(['#2f1c10', '#8a5533', '#cf9a5f', '#6b6660'])
    def renk(p, n, g):
        r = np.sqrt((p[:, 1] - 1.5) ** 2 + p[:, 2] ** 2) * F(2.2) + fbm(p * F(.35), 2, 9) * F(2); c = karis(O, A, np.clip(np.sin(r * 2.4) * .5 + .25, 0, 1)); c = karis(c, B, np.clip(fbm(p * F(.3), 3, 3) * 2.2, 0, .75)); return karis(c, K, (g - .4) * 1.7)
    a, k, r = kayac(par, 8, ince, renk, ((-10.5, -1, -4.5), (10.5, 6.4, 4.5)), zemin=-.5, bk=(.3, .4), kose=.12)
    return [('taslasmis-agac', a, k, r)], dict(ucgen=7000, adim=.095, puruz=.7)


def nehir():
    K = dogrusal(['#8f877a', '#a89e8c', '#77736d', '#b9ab95', '#5f5d5a']); W = dogrusal(['#ded9ce'])[0]
    def tane(i, b):
        def alan(p, ince=True): d = elips(bukum(p, .28, .5, i * 5), (0, 0, 0), b); return (d - fbm(p * F(3), 3, i) * F(.018) if ince else d), np.zeros(len(p), F)
        def renk(p, n, g):
            c = karis(K[i], K[i] * F(.62), np.clip(fbm(p * F(.6), 3, i) * 1.4 + .3, 0, 1)); c = c * (1 + gurultu(p * F(9), i) * F(.22))[:, None]; q = p @ v(.3, .9, .3) + fbm(p * F(.4), 2, i + 4) * 1.2; dm = np.clip(1 - np.abs(q - .4) * 5, 0, 1) * (i in (0, 2)); return karis(c, W, dm * .7)
        return (f'tas{i + 1}', alan, (tuple(-x - .7 for x in b), tuple(x + .7 for x in b)), renk)
    return [tane(i, b) for i, b in enumerate(((3.6, 2.2, 2.8), (3.0, 1.7, 2.3), (2.4, 1.6, 2.0), (1.9, 1.2, 1.5), (1.4, .95, 1.2)))], dict(ucgen=4200, adim=.08, puruz=.5, doku=768)


# ---------- kokler ----------
def dallan(a, r, bas, yon, boy, r0, r1, kat, egri=.8, cocuk=(1, 2), oran=(.5, .75), yukari=.25):
    P = [np.array(bas, float)]; d = np.array(yon, float); d /= np.linalg.norm(d); n = 5
    for i in range(n): d = d + r.normal(size=3) * egri * .34 + [0, yukari * .2, 0]; d /= np.linalg.norm(d); P.append(P[-1] + d * boy / n)
    for q in P: q[1] = max(q[1], .3)
    a.dal(P, list(np.linspace(r0, r1, n + 1) * (1 + r.uniform(-.12, .12, n + 1))), 4)
    if kat <= 0: return
    for _ in range(int(r.integers(cocuk[0], cocuk[1] + 1))):
        i = int(r.integers(2, n)); t = (P[i + 1] - P[i]) if i < n else P[i] - P[i - 1]; t = t / np.linalg.norm(t); y = t * .8 + r.normal(size=3) * .55 + [0, yukari, 0]; rr = np.interp(i, [0, n], [r0, r1])
        dallan(a, r, P[i], y, boy * r.uniform(*oran), rr * .78, max(r1 * .7, .07), kat - 1, egri, cocuk, oran, yukari)


def orumcek():
    r = np.random.default_rng(18); a = Ahsap(kaynak=.9, oluk=.13, sik=2.6, boyuna=.12, tohum=4); a.dal([(-2.6, .8, .3), (0, 1.8, 0), (2.4, 1.1, -.4)], [1.3, 1.7, 1.2])
    for i in range(10): t = i / 10 * 6.283 + r.uniform(-.3, .3); eg = r.uniform(.25, 1.25); dallan(a, r, (np.cos(t) * .8, 1.6, np.sin(t) * .5), (np.cos(t) * np.sin(eg), np.cos(eg), np.sin(t) * np.sin(eg) * .7), r.uniform(9, 17), r.uniform(.65, 1.0), .16, 2, 1.0, (1, 2))
    return [('odun', a.alan, ((-19, -.4, -14), (19, 21, 14)), ahsap_renk('#5a3c22', '#a47c52', '#dcc19a', '#8f6740'))], dict(ucgen=11000, adim=.13, puruz=.88)


def redmoor():
    r = np.random.default_rng(33); a = Ahsap(kaynak=.8, oluk=.1, sik=2.8, boyuna=.12, tohum=5); a.dal([(-1.8, .6, 0), (.2, 1.6, .2), (1.8, .8, 0)], [1.0, 1.3, .9])
    for i in range(13): t = i / 13 * 6.283 + r.uniform(-.25, .25); eg = r.uniform(.15, 1.3); dallan(a, r, (np.cos(t) * .6, 1.3, np.sin(t) * .4), (np.cos(t) * np.sin(eg), np.cos(eg), np.sin(t) * np.sin(eg) * .7), r.uniform(8, 16), r.uniform(.42, .7), .12, 2, 1.15, (1, 3), (.45, .7))
    return [('odun', a.alan, ((-18, -.4, -13), (18, 20, 13)), ahsap_renk('#2e130c', '#743c28', '#b8765a', '#5c2a1c'))], dict(ucgen=13000, adim=.12, puruz=.85)


def malezya():
    r = np.random.default_rng(6); a = Ahsap(kaynak=1.5, oluk=.24, sik=2.4, boyuna=.09, tohum=2); a.dal([(-13, 1.7, 1), (-6, 3.2, 0), (1, 3.9, -.6), (8, 5.6, .2), (13, 8.4, .8)], [1.9, 2.9, 2.8, 2.1, 1.0]); a.dal([(-9, 2.6, .4), (-11, 5.4, 1.4), (-14, 7.2, 1.6)], [1.6, 1.0, .45])
    a.dal([(2, 5, -.4), (3.4, 9, -1.2), (2.6, 12.6, -1.8)], [1.6, 1.0, .35]); a.dal([(5, 4.6, 0), (6.5, 1.8, 2.4), (8.4, .3, 4.4)], [1.6, 1.0, .5]); a.dal([(-3, 3, .8), (-3.8, 1.2, 3.6), (-5, .2, 5.4)], [1.5, .9, .4]); a.dal([(-2, 5, 0), (-3.4, 7.6, 1), (-3, 9.4, 1.6)], [1.3, .7, .35])
    a.delik_ac((-7.5, 3.8, 2.4), (1.7, 1.0, 1.5), .2, k=1.0); a.delik_ac((1.6, 3.4, 2.4), (2.4, .7, 1.2), .15, k=.9); a.ek.append(lambda p, d: smax(d, F(-.05) - p[:, 1], F(.3)))
    return [('odun', a.alan, ((-16.5, -.4, -5), (15, 14, 7)), ahsap_renk('#170d07', '#46301f', '#8d7256', '#5a3c26'))], dict(ucgen=9000, adim=.12, puruz=.8)


def mangrov():
    r = np.random.default_rng(12); a = Ahsap(kaynak=1.1, oluk=.18, sik=2.5, boyuna=.1, tohum=7); a.dal([(-9, 7.2, 0), (-3, 8.8, .5), (3, 8.4, -.4), (9, 10.6, .3)], [1.1, 1.7, 1.6, .8])
    for i in range(13): x = -8 + i * 1.35; t = r.uniform(0, 6.283); y = np.interp(x, [-9, -3, 3, 9], [7.2, 8.8, 8.4, 10.6]); b = r.uniform(2, 5); a.dal([(x, y, 0), (x + np.cos(t) * b * .6, y * .72, np.sin(t) * b * .7), (x + np.cos(t) * b, y * .3, np.sin(t) * b), (x + np.cos(t) * b * 1.25, -.2, np.sin(t) * b * 1.2)], [r.uniform(.7, 1.0), .6, .42, .24])
    for x in (-5, 1.5, 6): dallan(a, r, (x, 9, 0), (r.uniform(-.5, .5), 1, r.uniform(-.4, .4)), r.uniform(6, 9), .85, .15, 1, .8)
    return [('odun', a.alan, ((-15, -.4, -8), (15, 21, 8)), ahsap_renk('#1b110a', '#4c3626', '#97805f', '#3d2a1b'))], dict(ucgen=11000, adim=.12, puruz=.88)


def talawa():
    r = np.random.default_rng(27); a = Ahsap(kaynak=1.2, oluk=.2, sik=2.4, boyuna=.09, tohum=9); a.dal([(-3, .9, 0), (0, 2.2, 0), (3, 1.2, .4)], [1.6, 2.2, 1.5])
    for y, b, k in (((-.7, .9, .2), 19, 1.5), ((.55, 1, -.25), 17, 1.35), ((1, .35, .4), 13, 1.2), ((-1, .28, -.3), 12, 1.1)): dallan(a, r, (0, 2, 0), y, b, k, .28, 1, 1.25, (1, 2), (.4, .6), .15)
    return [('odun', a.alan, ((-18, -.4, -11), (18, 21, 11)), ahsap_renk('#0e0906', '#33261c', '#75614b', '#241912'))], dict(ucgen=9000, adim=.125, puruz=.78)


def manzanita():
    r = np.random.default_rng(41); a = Ahsap(kaynak=.8, oluk=.05, sik=1.8, boyuna=.07, tohum=3); a.dal([(0, -.2, 0), (.5, 3.4, .1), (.2, 6.6, 0)], [1.35, 1.05, .95])
    for i in range(5): t = i / 5 * 6.283 + .4; dallan(a, r, (.2, 6 + r.uniform(-1.6, .6), 0), (np.cos(t), 1.0, np.sin(t) * .7), r.uniform(9, 12), .75, .16, 2, .75, (1, 2), (.5, .72), .3)
    for i in range(5): kok_ayak(a, r, (0, 1.4, 0), i * 1.26 + .3, r.uniform(2.4, 3.6), .75)
    return [('odun', a.alan, ((-15, -.5, -11), (15, 23, 11)), ahsap_renk('#3c140d', '#84402c', '#c8906f', '#6e2f20', .6))], dict(ucgen=10000, adim=.12, puruz=.6)


URUN = {'tas-seiryu': seiryu, 'tas-ejderha': ejderha, 'tas-lav-tasi': lav, 'tas-kayrak': kayrak, 'tas-pagoda': pagoda, 'tas-taslasmis-agac': taslasmis, 'tas-nehir-tasi': nehir,
        'odun-orumcek-koku': orumcek, 'odun-red-moor': redmoor, 'odun-malezya': malezya, 'odun-mangrov': mangrov, 'odun-talawa': talawa, 'odun-manzanita': manzanita}
if __name__ == '__main__':
    ad, cikti, gecici = sys.argv[sys.argv.index('--') + 1:][:3]
    for a in (URUN if ad == 'hepsi' else ad.split(',')): p, o = URUN[a](); uret(a, p, f'{cikti}/{a}.glb', gecici, **o)
