"""Tankled dekor urunleri (fotograflara gore). Kullanim:
Blender -b --factory-startup --python dekorlar.py -- <urun|hepsi> <cikti klasoru> <gecici klasor>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tk_sekil import *
from tk_uret import uret, dogrusal


def karis(a, b, t):
    t = np.clip(t, 0, 1)[:, None]; return a * (1 - t) + b * t


def ahsap_renk(koyu, orta, acik, leke=None, guc=1.0):
    K, O, A = dogrusal([koyu, orta, acik]); LK = dogrusal([leke])[0] if leke else O
    def f(p, n, g):
        c = karis(K, O, (g - .35) * 2.4)
        c = karis(c, LK, (fbm(p * F(.22), 3, 5) + .1) * 1.6)
        c = karis(c, A, np.clip((g - .66) * 3.2, 0, 1) * (.35 + .65 * np.clip(fbm(p * F(.35), 2, 11) + .55, 0, 1)) * guc)
        return c * (1 + fbm(p * F(.9), 3, 3) * F(.3))[:, None]
    return f


def kok_ayak(a, r, merkez, yon, boy, kalin, dis=.15):
    """Zemine yayilan kok: govdeden cikar, yere iner, uca dogru incelir."""
    x, y, z = merkez; dx, dz = np.cos(yon), np.sin(yon)
    a.dal([(x, y, z), (x + dx * boy * .3, y * .55, z + dz * boy * .3), (x + dx * boy * .65, .55 * kalin + .1, z + dz * boy * .65 + r.uniform(-.5, .5)), (x + dx * boy, dis, z + dz * boy + r.uniform(-.8, .8))],
          [kalin, kalin * .85, kalin * .6, kalin * .22])


# ---------- Orman Siginagi: oyuklu kutuk ----------
def kutuk():
    r = np.random.default_rng(3); a = Ahsap(kaynak=1.5, oluk=.2, sik=2.6, boyuna=.1, tohum=1)
    a.dal([(-9.5, 3.3, 0), (-5, 4.6, 0), (0, 5.2, -.2), (5, 4.6, 0), (10, 3.6, .2)], [2.6, 3.5, 3.7, 3.4, 2.5])
    a.dal([(-6.5, 5.5, .3), (-4.4, 7.6, .4), (-3.2, 9.4, .3), (-2.7, 11.3, .2)], [1.9, 1.6, 1.3, .95])
    a.dal([(-3.4, 9.2, .3), (-4.9, 10.8, .5)], [.95, .5]); a.dal([(-2.9, 9.6, .2), (-1.2, 11, -.2)], [.85, .5])
    a.dal([(-2.4, 9.4, .1), (1, 8.4, -.3), (5, 7, -.3), (9, 5.6, 0)], [1.1, 1.0, .95, .7])
    a.dal([(-8, 4.6, .8), (-10, 6.6, 1), (-11.6, 8.3, .8)], [1.4, .95, .5]); a.dal([(-9, 4, 0), (-12.4, 5.4, -.4)], [1.3, .45])
    a.dal([(-9, 2.8, .6), (-12.6, 2.6, 1)], [1.4, .75]); a.dal([(-8.6, 1.8, -1), (-12, 1, -1.6)], [1.3, .6])
    a.dal([(8, 5, 0), (10.6, 6.6, -.2), (12, 8.2, -.3)], [1.2, .75, .4]); a.dal([(9, 3.6, .4), (12.6, 4.4, .6)], [1.7, .8]); a.dal([(9, 2.4, .8), (12.3, 1.9, 1.4)], [1.5, .7])
    a.dal([(-9, 2.2, 2), (-5.5, .9, 2.9), (-1.5, 1.1, 3), (3, 1.4, 2.9), (9, 1.6, 2)], [1.0, 1.05, .85, .9, 1.0])
    a.dal([(-6, 1.4, 2.6), (-6.8, .4, 3.8), (-7.4, .1, 4.8)], [1, .7, .3]); a.dal([(-.6, 1.2, 2.8), (-.2, .3, 4.2)], [.9, .35])
    a.dal([(-1.6, 1.2, 3), (-.7, 3.6, 3.3), (.8, 6, 2.7), (2.6, 7.6, 1.4)], [.8, .7, .8, .8]); a.dal([(-6.4, 1.2, 2.8), (-6.2, 4, 3), (-4.6, 6.6, 2.3)], [1.0, .95, 1.1])
    a.dal([(1.6, 2, 3.1), (4.6, 5.3, 3.0), (7.4, 6.3, 2)], [.7, .75, .6])
    a.delik_ac((0, 3.1, 0), (8.0, 1.7, 1.7), k=1.6)                                   # icteki bosluk
    a.delik_ac((-3.6, 3.7, 1), (1.95, 2.05, 9), k=1.3); a.delik_ac((.55, 5.0, 1), (.95, 1.7, 9), .25, k=1.0)
    a.delik_ac((4.7, 3.0, 4), (1.9, 1.05, 5), -.1, k=1.1); a.delik_ac((-9.4, 3.2, 0), (4.4, 1.3, 1.4), k=.7)
    a.ek.append(lambda p, d: smax(d, F(.0) - p[:, 1], F(.3)))
    return [('kutuk', a.alan, ((-14, -.6, -5.5), (14, 12.6, 6)), ahsap_renk('#2a170d', '#6e3f20', '#b3a18d', '#8a4d22'))], dict(ucgen=10000, adim=.095, puruz=.72)


# ---------- Gizli Magara: katmanli kayalik ----------
def kayalik():
    r = np.random.default_rng(12); par = []
    def levha(c, b, eg=0, n=9, k=.07): par.append((c, b, eg, np.random.default_rng(int(r.integers(1e9))), n, k))
    levha((-3.6, 7.0, 1), (8.4, .85, 5.6), .09, 10); levha((-2.6, 8.4, .6), (7.4, .95, 5.0), .1, 9); levha((-1.6, 9.8, -.2), (5.6, .8, 4.0), .1, 9)
    levha((1.2, 11.3, -1.2), (3.7, .55, 2.6), .03, 8); levha((1.6, 12.1, -1.6), (2.6, .45, 1.9), 0, 8); levha((-8, 6.3, 1.4), (3.7, .8, 3.8), .02, 8)
    for c, b in (((-8.3, 3, 2.2), (2.5, 3.6, 2.2)), ((-6.9, 1.6, 3.2), (1.5, 1.9, 1.5)), ((-9, 1.4, .2), (2.6, 2, 2.6))): levha(c, b, .05, 8, .1)
    levha((5.2, 1.5, 3.4), (3.4, 1.7, 2.7), 0, 9, .1); levha((5.4, 3.7, 3.2), (3.1, .8, 2.5), .04, 8); levha((5.0, 5.1, 3.0), (3.9, .7, 2.9), -.03, 9); levha((7.4, 6.8, 2), (4.4, .8, 3.0), -.05, 9)
    levha((6.4, 2.6, 1.2), (2.5, 3.2, 2.4), 0, 8, .1)
    for c, b in (((8.2, 8.4, -2.2), (1.3, 4.0, 1.9)), ((10.4, 5.2, -1.2), (1.6, 4.8, 2.5)), ((11.8, 3.6, .2), (1.3, 3.9, 2.4)), ((9.4, 3, -3.4), (3, 3.6, 2)), ((6.6, 9.4, -3), (1.2, 2.4, 1.4))): levha(c, b, -.12, 8, .1)
    levha((-1, 4, -4.6), (9.5, 4.6, 1.5), .02, 11, .1); levha((2.6, 9.4, -3.2), (4.4, 1.7, 1.9), .03, 9)
    tohum = [q[3].bit_generator.state for q in par]
    def alan(p, ince=True):
        d = np.full(len(p), 99, F)
        q0 = p + np.stack([fbm(p * F(.5), 2, 1), fbm(p * F(.5), 2, 2), fbm(p * F(.5), 2, 3)], 1) * F(.28)
        for (c, b, eg, g, n, k), t in zip(par, tohum):
            g.bit_generator.state = t; q = q0 - v(*c); co, si = np.cos(eg), np.sin(eg)
            q = np.stack([q[:, 0] * co + q[:, 1] * si, -q[:, 0] * si + q[:, 1] * co, q[:, 2]], 1).astype(F)
            d = smin(d, cokyuz(q, (0, 0, 0), b, g, n, .3, k), F(.16))
        g = np.zeros(len(p), F)
        if ince:
            y = p[:, 1] + fbm(p * F(.3), 3, 8) * F(1.6)                                # yatay damarlar
            kat = 1 - np.abs(gurultu(np.stack([p[:, 0] * F(.12), y * F(1.7), p[:, 2] * F(.12)], 1).astype(F), 4)); kat = kat ** 6
            yar = sirt(np.stack([p[:, 0] * F(.8), p[:, 1] * F(.3), p[:, 2] * F(.8)], 1).astype(F), 3, 6) ** 5
            g = np.maximum(kat * F(.8), yar)
            d = d + kat * F(.07) + yar * F(.13) - fbm(p * F(.9), 3, 7) * F(.13)
        return smax(d, -p[:, 1], F(.2)), g
    K, O, A = dogrusal(['#1f2326', '#41464b', '#6c7277'])
    def renk(p, n, g):
        c = karis(O, K, g * 1.1); c = karis(c, A, np.clip(fbm(p * F(1.4), 4, 9) * 1.5 + n[:, 1] * .35 - .1, 0, .55)); return c * (1 + fbm(p * F(.3), 2, 4) * F(.4))[:, None]
    return [('kayalik', alan, ((-14, -.6, -8), (15, 14, 8.5)), renk)], dict(ucgen=11000, adim=.1, puruz=.82, ao_mesafe=4)


# ---------- Orman Gecidi: kemer kok ----------
def kok():
    r = np.random.default_rng(21); a = Ahsap(kaynak=1.0, oluk=.2, sik=2.4, boyuna=.14, tohum=3)
    def kemer(t, kal=0, faz=0):                                                        # t: 0 sol ayak .. 1 sag ayak
        x = -np.cos(t * np.pi) * 7.4; y = np.sin(t * np.pi) ** .75 * 9.6 + .3; f = t * 7 + faz
        return (x * (1 + kal * .13 * np.cos(f)) + .35 * np.sin(t * 9), y + kal * 1.05 * np.cos(f) * np.sin(t * np.pi) + .3 * np.sin(t * 13), kal * 1.25 * np.sin(f) + .3 * np.sin(t * 6))
    a.dal([kemer(t) for t in np.linspace(0, 1, 11)], [1.7, 1.3, 1.0, .95, .9, .9, .9, .95, 1.0, 1.3, 1.7], 4)
    for faz, kl in ((0, .85), (2.1, .7), (4.2, .8), (5.4, .5)): a.dal([kemer(t, 1, faz) for t in np.linspace(.02, .98, 13)], [kl * 1.25, kl, kl * .9, kl, kl * 1.25], 4)
    for t, dx, dy, dz, k in ((.36, -1.4, 3.6, .3, .75), (.3, -2.3, 1.7, .8, .6), (.45, -.5, 1.6, .5, .55), (.52, .4, 1.8, -.5, .5), (.62, 1.7, 3.3, .2, .75), (.7, 2.2, 1.8, .5, .7), (.74, 2.6, .9, -.6, .6), (.57, .9, 1.3, 1.1, .4)):
        x, y, z = kemer(t); a.dal([(x, y, z), (x + dx * .5, y + dy * .55, z + dz * .4), (x + dx, y + dy, z + dz)], [k * 1.25, k * .8, k * .5])
        if dy > 3: a.dal([(x + dx * .75, y + dy * .75, z), (x + dx * .5, y + dy * 1.15, z + .5)], [k * .5, k * .22])
    for yan in (-1, 1):
        for i in range(9):                                                             # yana uzanan dallar
            t = .5 + yan * r.uniform(.2, .44); x, y, z = kemer(t); b = r.uniform(3, 6.2); dz = r.uniform(-2.6, 3)
            a.dal([(x, y, z), (x + yan * b * .5, y + r.uniform(-.6, .7), z + dz * .5), (x + yan * b, y + r.uniform(-.8, 1.5), z + dz)], [r.uniform(.75, 1.0), .6, .26])
        for i in range(13):                                                            # yere yayilan kokler
            yon = (0 if yan > 0 else np.pi) + r.uniform(-1.75, 1.75); kok_ayak(a, r, (yan * 7.2, r.uniform(1.6, 4), r.uniform(-.5, .5)), yon, r.uniform(3.6, 8), r.uniform(.7, 1.15))
    a.ek.append(lambda p, d: smax(d, F(-.05) - p[:, 1], F(.3)))
    return [('kok', a.alan, ((-15.5, -.5, -8), (15.5, 14.6, 8)), ahsap_renk('#24180f', '#5f452f', '#a5886a', '#73543a'))], dict(ucgen=13000, adim=.105, puruz=.88)


# ---------- Kadim Totem ----------
def totem():
    r = np.random.default_rng(5); a = Ahsap(kaynak=1.3, oluk=.09, sik=3.0, boyuna=.1, tohum=6)
    a.dal([(0, .8, 0), (0, 5, 0), (-.2, 9, 0), (-.5, 12.5, 0), (-.7, 15.2, 0)], [4.6, 4.0, 3.0, 1.8, .85])
    a.delik_ac((0, 1.4, 0), (2.4, 1.6, 2.4), k=.8)
    for x, y, rx, ry, d in ((-1.3, 7.1, 1.3, 1.7, .15), (1.15, 9.3, .98, 1.02, 0), (.05, 11.8, .58, .7, .2), (1.4, 4.4, 1.6, 1.65, -.3), (-2.1, 3.0, 1.1, 1.05, .5)): a.delik_ac((x, y, 0), (rx, ry, 9), d, k=1.1)
    def yan_delik(p, d):
        q = p[:, [2, 1, 0]]
        for x, y, rx, ry in ((.2, 5.6, 1.5, 1.6), (-.6, 9.4, .85, 1.0), (1.9, 2.6, 1.0, 1.0), (-1.9, 2.8, 1.0, 1.1)): d = smax(d, -elips(q, (x, y, 0), (rx * F(.8), ry * F(.8), 9)), F(1.4))
        return smax(d, F(-.05) - p[:, 1], F(.3))
    a.ek.append(yan_delik)
    ust = Ahsap.alan
    kol = Ahsap(kaynak=.9, oluk=.12, sik=3.2, boyuna=.14, tohum=8)
    for ac, y, b, k, yk in ((0, 6.0, 2.1, .72, .7), (3.2, 5.6, 2.2, .75, .5), (.3, 8.6, 2.0, .7, .9), (2.9, 8.3, 1.9, .68, 1.0), (.1, 10.8, 1.8, .6, 1.0), (3.3, 10.6, 1.7, .55, 1.1), (.5, 12.8, 1.7, .5, 1.5), (2.7, 12.6, 1.5, .48, 1.0),
                            (.2, 3.7, 2.4, .8, .7), (3.0, 3.9, 2.3, .8, .7), (-.6, 14, 1.0, .38, 1.0)):
        rr = np.interp(y, [0, 5, 9, 12.5, 15.2], [4.4, 3.6, 2.5, 1.4, .6]) - .5; cx = np.interp(y, [5, 9, 12.5, 15], [0, -.2, -.5, -.7]); c, s = np.cos(ac), np.sin(ac)
        kol.dal([(cx + c * rr, y, s * rr), (cx + c * (rr + b * .55), y + yk * .45, s * (rr + b * .55)), (cx + c * (rr + b), y + yk, s * (rr + b))], [k * 1.35, k * .8, k * .62])
        for j in (-1, 1): kol.dal([(cx + c * (rr + b * .85), y + yk * .85, s * (rr + b * .85)), (cx + c * (rr + b * 1.2) - s * j * .25, y + yk + .3 + .25 * j, s * (rr + b * 1.2) + c * j * .3)], [k * .5, k * .3])
    for j in range(3): kol.dal([(-.7, 14.8, 0), (-.7 + .4 * (j - 1), 16.1, .25 * (j % 2))], [.55, .28])
    for i in range(9):
        yon = i / 9 * 2 * np.pi + r.uniform(-.2, .2); c, s = np.cos(yon), np.sin(yon); kok_ayak(kol, r, (c * 3.4, 2.4, s * 3.0), yon, r.uniform(3.0, 4.2), r.uniform(.95, 1.25), .3)
        for j in (-1, 1): kol.dal([(c * 5.6, .65, s * 5.2), (c * 7 - s * j * .9, .25, s * 6.6 + c * j * .9)], [.6, .28])
    def alan(p, ince=True):
        d1, g1 = a.alan(p, ince); d2, g2 = kol.alan(p, ince); w = 1 / (1 + np.exp(np.clip((d2 - d1) * 5, -30, 30)))
        return smax(smin(d1, d2, F(.9)), F(-.05) - p[:, 1], F(.3)), g1 * (1 - w) + g2 * w
    return [('totem', alan, ((-8.6, -.5, -8.2), (8.6, 17, 8.2)), ahsap_renk('#3a2718', '#8b6a49', '#cdb08c', '#9a7450', .8))], dict(ucgen=12000, adim=.09, puruz=.85)


# ---------- Bilge Agac ----------
def agac():
    r = np.random.default_rng(9); a = Ahsap(kaynak=1.1, oluk=.13, sik=1.7, boyuna=.1, tohum=2)
    a.dal([(0, .3, 0), (-.1, 2.5, 0), (.05, 4.6, 0), (.1, 6.8, 0)], [2.0, 1.55, 1.35, 1.35])
    for i in range(5):
        t = i / 5 * 2 * np.pi; f = lambda y, k: (np.cos(t + y * .28) * k, y, np.sin(t + y * .28) * k)
        a.dal([f(.4, 1.6), f(2.4, 1.15), f(4.6, .95), f(6.8, .9)], [.8, .55, .5, .55])
    for i in range(9): kok_ayak(a, r, (np.cos(i * .7) * 1.1, 2.2, np.sin(i * .7) * 1.1), i * .7 + r.uniform(-.15, .15), r.uniform(2.6, 3.6), r.uniform(.7, .95), .3)
    a.delik_ac((.15, 4.4, 1.7), (.28, .85, .9), .08, k=.5)
    def d(*x, k): a.dal(x, k)
    d((-.4, 6.3, 0), (-2.0, 8.6, .2), (-4.2, 10.1, .3), (-5.6, 11.6, .2), (-7.4, 12.2, 0), (-8.2, 13.0, -.1), k=[1.05, .85, .62, .42, .3, .12])
    d((-3.7, 9.8, .3), (-4.3, 11.6, .8), (-4.3, 13.6, .9), k=[.5, .34, .1]); d((-2.6, 9.1, .2), (-3.8, 9.6, -1.6), (-5, 11, -2.7), k=[.5, .32, .1])
    d((-.6, 5.6, .3), (-2.3, 6.6, .9), (-3.6, 8.2, 1.2), (-4.1, 9.6, 1.1), k=[.75, .5, .36, .12]); d((-2.2, 6.5, .8), (-2.4, 8.2, 1.5), (-2.1, 9.8, 1.8), k=[.36, .24, .08])
    d((.2, 6.8, 0), (.9, 9.0, -.2), (.9, 10.9, -.3), (1.1, 12.7, -.2), (.7, 14.0, -.1), (1.0, 15.7, 0), k=[1.0, .7, .5, .38, .26, .1])
    d((.9, 10.6, -.3), (-.4, 12.1, .2), (-1.6, 13.2, .5), (-1.2, 14.9, .5), k=[.5, .36, .26, .08]); d((1.1, 12.7, -.2), (2.5, 13.6, 0), (3.4, 15.3, .1), k=[.34, .24, .08]); d((2.4, 13.5, 0), (2.5, 15.6, -.3), k=[.2, .07])
    d((.5, 6.6, 0), (2.4, 8.2, .3), (4.4, 9.2, .4), (5.8, 10.6, .3), (6.0, 12.4, .1), k=[1.0, .78, .55, .36, .1])
    d((3.4, 8.8, .4), (4.0, 10.3, 1.2), (3.7, 11.6, 1.6), k=[.42, .26, .08]); d((4.6, 9.4, .4), (5.0, 11.2, -.6), (4.6, 12.6, -.9), k=[.4, .24, .08]); d((2.0, 7.9, .3), (2.4, 9.4, 1.4), (1.8, 10.5, 2), k=[.42, .26, .08])
    d((5.4, 10.2, .3), (6.9, 11.0, 1.0), (7.2, 12.4, 1.1), k=[.3, .2, .07]); d((1.6, 7.6, -.2), (2.8, 8.4, -1.8), (3.6, 10.2, -2.8), (3.3, 11.6, -3), k=[.6, .42, .26, .08])
    a.ek.append(lambda p, dd: smax(dd, F(-.05) - p[:, 1], F(.25)))
    return [('agac', a.alan, ((-9.2, -.4, -4.8), (8.2, 16.4, 4.8)), ahsap_renk('#1a0c05', '#3f2010', '#7a4e32', '#4c2814', .5))], dict(ucgen=11000, adim=.075, puruz=.5, ao_mesafe=2)


# ---------- Sisli Doruklar: sivri kayalar (5 boy, tek dosya) ----------
def kayalar():
    K, O, A = dogrusal(['#1d2226', '#3d464e', '#aab3b9'])
    def renk(p, n, g):
        c = karis(O, K, np.clip(g * .9, 0, 1) * .8); dam = np.clip(1 - np.abs(gurultu(np.stack([p[:, 0] * F(.75), p[:, 1] * F(.2), p[:, 2] * F(.75)], 1).astype(F), 31)) * 16, 0, 1)
        c = karis(c, A, dam * .75 * np.clip(fbm(p * F(.4), 2, 2) + .7, 0, 1)); return karis(c, A, np.clip(fbm(p * F(1.3), 3, 14) * .9, 0, .3)) * (1 + fbm(p * F(.35), 2, 4) * F(.35))[:, None]
    def tane(no, H, parca):
        rr = np.random.default_rng(100 + no); pl = []
        for i in range(parca):
            h = H * (1 if i == 0 else rr.uniform(.28, .72)); an = rr.uniform(0, 6.28); uz = 0 if i == 0 else H * rr.uniform(.12, .24)
            pl.append((np.cos(an) * uz, np.sin(an) * uz * .8, h, H * (.21 if i == 0 else rr.uniform(.1, .16)), rr.uniform(.1, .3) * rr.choice([-1, 1]), rr.uniform(-.12, .12), int(rr.integers(1e9))))
        def alan(p, ince=True):
            d = np.full(len(p), 99, F); q0 = p + np.stack([fbm(p * F(.45), 2, no), fbm(p * F(.3), 2, no + 1) * 0, fbm(p * F(.45), 2, no + 2)], 1) * F(.6)
            for x, z, h, rad, ex, ez, t in pl:
                g = np.random.default_rng(t); y = np.clip(q0[:, 1] / F(h), -.3, 1.3); qx = q0[:, 0] - F(x) - ex * q0[:, 1]; qz = (q0[:, 2] - F(z) - ez * q0[:, 1]) * F(1.35); e = None
                for i in range(9):                                                      # dikey, yukari daralan yuzler
                    an = 6.283 * (i + g.random() * .8) / 9; dar = g.uniform(.75, 1.0); us = g.uniform(1.1, 2.6)
                    yz = (qx * np.cos(an) + qz * np.sin(an)) - F(rad * g.uniform(.8, 1.15)) * (1 - dar * np.clip(y, 0, 1.2) ** F(us)); e = yz if e is None else smax(e, yz, F(.12))
                e = smax(e, (q0[:, 1] - h) * F(.6) + qx * F(g.uniform(-.5, .5)), F(.15)); d = smin(d, e * F(.9), F(.18))
            g = np.zeros(len(p), F)
            if ince:
                g = sirt(np.stack([p[:, 0] * F(.95), p[:, 1] * F(.13), p[:, 2] * F(.95)], 1).astype(F), 3, no * 3) ** 4
                d = d + g * F(.3) - np.abs(gurultu(np.stack([p[:, 0] * F(1.7), p[:, 1] * F(.35), p[:, 2] * F(1.7)], 1).astype(F), 9)) * F(.22) - fbm(p * F(2), 3, 5) * F(.09)
            return smax(d, F(-.05) - p[:, 1], F(.15)), g
        w = H * .55 + .6; return (f'kaya{no}', alan, ((-w, -.4, -w), (w, H + 1, w)), renk)
    return [tane(1, 15, 5), tane(2, 11, 4), tane(3, 8, 5), tane(4, 6, 4), tane(5, 4.5, 3)], dict(ucgen=13000, adim=.075, puruz=.8, ao_mesafe=2.2)


URUN = dict(kutuk=kutuk, kayalik=kayalik, kok=kok, totem=totem, agac=agac, kayalar=kayalar)
if __name__ == '__main__':
    ad, cikti, gecici = sys.argv[sys.argv.index('--') + 1:][:3]
    for a in (URUN if ad == 'hepsi' else ad.split(',')):
        p, o = URUN[a](); uret('dekor-' + a, p, f'{cikti}/dekor-{a}.glb', gecici, **o)
