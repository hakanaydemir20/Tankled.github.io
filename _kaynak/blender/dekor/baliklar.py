"""Akvaryum baliklari: govde, pul, solungac, goz ve isinli yuzgecler sayisal olarak uretilir (.glb).
Blender -b --factory-startup --python baliklar.py -- <tur|hepsi> <cikti klasoru> <gecici klasor>
Birim cm. Balik +x yonune bakar; y yukari. TEXCOORD_1 = (esneklik, yuzgec ici konum)."""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from tk_sekil import gurultu, fbm, sirt, F

W, H, GH = 1024, 640, 512          # govde dokusu; alttaki 128 satir goz ve biyik


def yumusak(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def ara(x, y, q):
    """Tekduze kubik ara deger (tasma yapmaz)."""
    x, y, q = map(lambda a: np.asarray(a, float), (x, y, q)); h = np.diff(x); d = np.diff(y) / h; m = np.zeros(len(x))
    k = d[:-1] * d[1:] > 0; w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]
    m[1:-1][k] = (w1 + w2)[k] / (w1[k] / d[:-1][k] + w2[k] / d[1:][k]); m[0], m[-1] = d[0], d[-1]
    i = np.clip(np.searchsorted(x, q) - 1, 0, len(h) - 1); t = (q - x[i]) / h[i]
    return (1 + 2 * t) * (1 - t) ** 2 * y[i] + t * (1 - t) ** 2 * h[i] * m[i] + t * t * (3 - 2 * t) * y[i + 1] + t * t * (t - 1) * h[i] * m[i + 1]


def hx(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def kar(a, b, t): return a + (np.asarray(b) - a) * np.asarray(t)[..., None]


class Balik:
    def __init__(s, ad, L, u, ust, alt, en, orta=None, p=1.0, q=.9, burun=.06):
        s.burun = burun
        s.ad, s.L, s.u, s.ust, s.alt, s.en, s.p, s.q = ad, L, u, ust, alt, en, p, q
        s.orta = orta or [0] * len(u); s.kose, s.uc, s.fk, s.fu = [], [], [], []

    def kesit(s, U):
        us, al, en, o = [ara(s.u, a, U) * s.L for a in (s.ust, s.alt, s.en, s.orta)]; b = np.clip(U / s.burun, 0, 1); k = np.sqrt(np.clip(1 - (1 - b) ** 2, 0, 1)) * .97 + .03 * b      # yuvarlak burun
        return [us * k, al * k, en * k * np.sqrt(np.clip((1.012 - U) / .07, 0, 1)), o]

    def nokta(s, U, V, yan=1):
        U, V = np.broadcast_arrays(np.asarray(U, float), np.asarray(V, float)); us, al, en, o = s.kesit(U.ravel()); us, al, en, o = [a.reshape(U.shape) for a in (us, al, en, o)]
        f = (V - .5) * np.pi; sn, cs = np.sin(f), np.cos(f)
        y = o + np.where(sn > 0, us, al) * np.sign(sn) * np.abs(sn) ** s.p; z = en * np.abs(cs) ** s.q * yan
        return np.stack([(.5 - U) * s.L, y, z], -1)

    # ---- ag ----
    def ekle(s, P, uv, ucgen, esnek=None, yuzgec=False, N=None):
        k, u = (s.fk, s.fu) if yuzgec else (s.kose, s.uc); n0 = sum(len(a[0]) for a in k)
        if N is None:
            N = np.zeros_like(P); a, b, c = P[ucgen[:, 0]], P[ucgen[:, 1]], P[ucgen[:, 2]]; fn = np.cross(b - a, c - a)
            for j in range(3): np.add.at(N, ucgen[:, j], fn)
            N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
        k.append((P, N, uv, np.zeros((len(P), 2)) if esnek is None else esnek)); u.append(ucgen + n0)

    @staticmethod
    def izgara(n, m, ters=False):
        i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); t = np.concatenate([np.stack([a, a + m, a + 1], 1), np.stack([a + 1, a + m, a + m + 1], 1)])
        return t[:, ::-1] if ters else t

    def govde_ag(s, nu=60, nv=26):
        U = np.concatenate([np.linspace(0, 1, nu) ** 1.35])
        V = np.linspace(0, 1, nv)
        for yan in (1, -1):
            P = s.nokta(U[:, None], V[None, :], yan); e = 1e-3
            dU = s.nokta(np.clip(U + e, 0, 1)[:, None], V[None], yan) - s.nokta(np.clip(U - e, 0, 1)[:, None], V[None], yan)
            dV = s.nokta(U[:, None], np.clip(V + e, 0, 1)[None], yan) - s.nokta(U[:, None], np.clip(V - e, 0, 1)[None], yan)
            N = np.cross(dV, dU) * yan; N[:, 0] = [1, 0, 0]
            N[:, 0 if yan else 0] = N[:, 0]; N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12
            N[1:, 0] = [0, -1, 0]; N[1:, -1] = [0, 1, 0]; N[0] = [1, 0, 0]
            uv = np.stack(np.broadcast_arrays(U[:, None] * (W - 2) / W + 1 / W, ((1 - V[None]) * (GH - 2) + 1) / H), -1)
            s.ekle(P.reshape(-1, 3), uv.reshape(-1, 2), s.izgara(nu, nv, yan > 0), N=N.reshape(-1, 3))
            n = nv; o = np.vstack([P[-1], P[-1].mean(0)[None] * [1, 1, 0]]); a = np.arange(n - 1); t = np.stack([a, a + 1, np.full(n - 1, n)], 1)
            s.ekle(o, np.tile(uv[-1, n // 2], (n + 1, 1)), t if yan > 0 else t[:, ::-1])

    def goz(s, U, V, r, cikik=.32):
        n, m = 11, 22; a = np.linspace(0, np.pi / 2, n); b = np.linspace(0, 2 * np.pi, m)
        for yan in (1, -1):
            c = s.nokta(U, V, yan); e = 1e-2; nr = np.cross(s.nokta(U, V + e, yan) - s.nokta(U, V - e, yan), s.nokta(U + e, V, yan) - s.nokta(U - e, V, yan)) * yan
            nr /= np.linalg.norm(nr); nr = nr * [.6, .5, 1]; nr /= np.linalg.norm(nr); t = np.cross([0, 1, 0], nr); t /= np.linalg.norm(t); t *= np.sign(t[0]) or 1; y = np.cross(nr, t); y *= np.sign(y[1]) or 1
            sa, ca, cb, sb = np.sin(a)[:, None], np.cos(a)[:, None], np.cos(b)[None], np.sin(b)[None]
            yer = lambda k: c - nr * r * .12 + r * (sa * cb)[..., None] * t + r * (sa * sb)[..., None] * y + r * k * np.broadcast_to(ca, (n, m))[..., None] * nr
            P = yer(cikik * 1.6); N = (sa * cb)[..., None] * t + (sa * sb)[..., None] * y + np.broadcast_to(ca, (n, m))[..., None] * nr * 1.5; N /= np.linalg.norm(N, axis=-1, keepdims=True)
            uv = np.stack([(64 + 60 * sa * cb) / W, (GH + 64 - 60 * sa * sb) / H], -1); tr = s.izgara(n, m)
            p0, p1, p2 = P.reshape(-1, 3)[tr[m * 5]]
            if np.cross(p1 - p0, p2 - p0) @ nr < 0: tr = tr[:, ::-1]
            s.ekle(P.reshape(-1, 3), uv.reshape(-1, 2), tr, N=N.reshape(-1, 3))

    def biyik(s, bas, yon, boy, r, kivrim):
        n, m = 9, 6; bas, yon, kivrim = map(np.array, (bas, yon, kivrim)); t = np.linspace(0, 1, n)[:, None]; C = bas + yon * boy * t + kivrim * boy * t * t
        T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); A = np.cross(T, [0.01, 1, .02]); A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(T, A); f = np.linspace(0, 2 * np.pi, m); rr = r * (1 - .85 * t)
        N = A[:, None] * np.cos(f)[None, :, None] + B[:, None] * np.sin(f)[None, :, None]; P = C[:, None] + N * rr[:, None]
        uv = np.full((n, m, 2), 0.0); uv[..., 0] = (192) / W; uv[..., 1] = (GH + 20 + 88 * t) / H
        e = np.zeros((n, m, 2)); e[..., 0] = t * .35; s.ekle(P.reshape(-1, 3), uv.reshape(-1, 2), s.izgara(n, m, True), e.reshape(-1, 2), N=N.reshape(-1, 3))

    def yuzgec(s, taban, yon, bolge, m=12, kivrim=(0, 0, 0), dalga=0, sik=2, faz=0, esnek=1):
        """taban/yon: (n,3). Isinlar tabandan uca; kivrim: orta noktanin kaymasi."""
        B, D = np.asarray(taban, float), np.asarray(yon, float); n = len(B); t = np.linspace(0, 1, m); a = np.linspace(0, 1, n); K = np.broadcast_to(np.asarray(kivrim, float), (n, 3))
        P = B[:, None] + D[:, None] * t[None, :, None] + K[:, None] * (4 * t * (1 - t))[None, :, None]
        if dalga:
            nr = np.cross(D[n // 2], B[-1] - B[0]); nr /= np.linalg.norm(nr) + 1e-9
            P = P + nr * (dalga * np.sin(a[:, None] * sik * 2 * np.pi + faz + t[None] * 1.5) * t[None] ** 1.6 * np.linalg.norm(D, axis=1)[:, None])[..., None]
        x0, y0, x1, y1 = bolge; uv = np.stack(np.broadcast_arrays(x0 + (x1 - x0) * (.004 + .992 * a[:, None]), y0 + (y1 - y0) * (.004 + .992 * t[None])), -1)
        s.ekle(P.reshape(-1, 3), uv.reshape(-1, 2), s.izgara(n, m), np.stack(np.broadcast_arrays(t[None] * esnek, a[:, None]), -1).reshape(-1, 2), True)

    # ---- doku ----
    def doku_alani(s):
        U, V = np.meshgrid((np.arange(W) + .5) / W, 1 - (np.arange(GH) + .5) / GH); us, al, en, o = s.kesit(np.linspace(0, 1, W))
        g = np.pi * np.sqrt(((us + al) / 2) ** 2 / 2 + en ** 2 / 2); S = U * s.L; Y = (V - .5) * g[None]          # Y: yan cizgiden yay uzakligi (cm)
        return U, V, S, Y, g


def pul(S, Y, b, U):
    """Ust uste binen pullar: (yukseklik, kenar) — ondeki pul arkadakinin ustunde."""
    a, c = S / b, Y / (b * .56); en = np.full(S.shape, 1e9); yk = np.zeros(S.shape); kn = np.zeros(S.shape)
    for dr in (-1, 0, 1, 2):
        r = np.floor(c) + dr; k = .5 * (np.mod(r, 2))
        for dx in (-1, 0, 1):
            cx = np.floor(a - k) + k + dx; x, y = a - cx, (c - r) * .56; d = np.sqrt((x * .92) ** 2 + (y * 1.02) ** 2) / .62; m = (d < 1) & (cx < en)
            en = np.where(m, cx, en); yk = np.where(m, .35 + .65 * np.clip(x / .6, -.3, 1) - .5 * d ** 6, yk); kn = np.where(m, yumusak(.78, .99, d), kn)
    return yk, kn


def normal_yap(h, dS, dY):
    """h: yukseklik (cm); dS, dY: bir pikselin gercek boyu."""
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / (2 * dS); gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / (2 * dY)
    n = np.stack([-gx, gy, np.ones_like(h)], -1); return n / np.linalg.norm(n, axis=-1, keepdims=True) * .5 + .5


def isin(a, t, N, kalin=.09, dal=.42, dal2=.75):
    """Yuzgec isinlari: uca dogru ikiye, sonra dorde ayrilir. 0..1 cizgi siddeti."""
    k = a * N; c = np.floor(k) + .5; ac = .25 * yumusak(dal, 1.05, t); ac2 = .11 * yumusak(dal2, 1.1, t); d = np.full(a.shape, 9.0)
    for e in (-1, 1):
        for f in (-1, 1): d = np.minimum(d, np.abs(k - c - e * ac - f * ac2))
    return np.exp(-(d / (kalin * (1.15 - .5 * t))) ** 2) * (.82 + .18 * np.sin(t * 130))


def kenar(a, t, N, dis=.03, sac=0, tohum=0):
    g = np.abs(np.sin(np.pi * a * N)); uc = 1 - dis * (1 - g) * .9 - .01
    if sac: uc = uc - sac * (.5 + .5 * gurultu(np.stack([a.ravel() * N * .35, a.ravel() * 0 + tohum, a.ravel() * 0], 1).astype(F), 5).reshape(a.shape))
    return 1 - yumusak(uc - .025, uc, t)


def bolge_izgara(b, w, h): return np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)


def alacali(a, t, olc, tohum, okt=3): return fbm(np.stack([a.ravel() * olc[0], t.ravel() * olc[1], np.full(a.size, tohum)], 1).astype(F), okt, tohum).reshape(a.shape)


def goz_dokusu(iris, ust, zemin='#101214', bebek=.46):
    y, x = np.mgrid[0:128, 0:128]; x, y = (x - 63.5) / 60, (y - 63.5) / 60; r = np.sqrt(x * x + y * y); a = np.arctan2(y, x); lif = .82 + .18 * np.sin(a * 40 + 3 * np.sin(a * 7)) * yumusak(.5, .9, r)
    c = kar(np.ones((128, 128, 3)) * hx(iris), hx(ust), yumusak(.25, -.7, y)) * lif[..., None]; c = kar(c, hx('#f4e7b0'), np.exp(-((r - bebek - .05) / .035) ** 2) * .6)
    c = kar(c, hx('#040506'), 1 - yumusak(bebek - .03, bebek + .02, r)); return kar(c, hx(zemin), yumusak(.82, .97, r))


def yaz(b, tip_w, renk, nrm, orm, yz, gecici, cikti):
    def webp(a, ad, kal, alfa=False):
        h, w = a.shape[:2]; im = bpy.data.images.new(ad, w, h, alpha=alfa); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'STRAIGHT'; o = np.ones((h, w, 4), F); o[..., :a.shape[2]] = np.clip(a, 0, 1)
        im.pixels.foreach_set(o[::-1].ravel()); im.file_format = 'WEBP'; y = f'{gecici}/{ad}.webp'; im.save(filepath=y, quality=kal); bpy.data.images.remove(im); return open(y, 'rb').read()
    ad = f'balik-{b.ad}'; res = [webp(renk, ad + '-renk', 80), webp(nrm, ad + '-normal', 72), webp(orm, ad + '-orm', 60), webp(yz, ad + '-yuzgec', 74, True)]
    ik = bytearray(); bv, ac = [], []
    def ek(x, hedef=None, adim=None):
        while len(ik) % 4: ik.append(0)
        d = {'buffer': 0, 'byteOffset': len(ik), 'byteLength': len(x)}; d.update({'target': hedef} if hedef else {}); d.update({'byteStride': adim} if adim else {}); ik.extend(x); bv.append(d); return len(bv) - 1
    mesh = []
    for kk, uu, mt in ((b.kose, b.uc, 0), (b.fk, b.fu, 1)):
        P, N, T, E = [np.concatenate([k[i] for k in kk]) for i in range(4)]; I = np.concatenate(uu); n = len(P); q = np.zeros((n, 4), np.int8); q[:, :3] = np.round(N * 127)
        ac += [{'bufferView': ek(P.astype(F).tobytes(), 34962, 12), 'componentType': 5126, 'count': n, 'type': 'VEC3', 'min': P.min(0).tolist(), 'max': P.max(0).tolist()},
               {'bufferView': ek(q.tobytes(), 34962, 4), 'componentType': 5120, 'normalized': True, 'count': n, 'type': 'VEC3'},
               *[{'bufferView': ek(np.round(np.clip(x, 0, 1) * 65535).astype(np.uint16).tobytes(), 34962, 4), 'componentType': 5123, 'normalized': True, 'count': n, 'type': 'VEC2'} for x in (T, E)],
               {'bufferView': ek(I.astype(np.uint16).tobytes(), 34963), 'componentType': 5123, 'count': int(I.size), 'type': 'SCALAR'}]
        k = len(ac) - 5; mesh.append({'primitives': [{'attributes': {'POSITION': k, 'NORMAL': k + 1, 'TEXCOORD_0': k + 2, 'TEXCOORD_1': k + 3}, 'indices': k + 4, 'material': mt}]})
    img = [{'bufferView': ek(r), 'mimeType': 'image/webp'} for r in res]
    while len(ik) % 4: ik.append(0)
    j = {'asset': {'version': '2.0', 'generator': 'Tankled balik'}, 'scene': 0, 'scenes': [{'nodes': [0, 1]}], 'nodes': [{'name': 'govde', 'mesh': 0}, {'name': 'yuzgec', 'mesh': 1}], 'meshes': mesh, 'accessors': ac, 'bufferViews': bv, 'images': img,
         'textures': [{'sampler': 0, 'extensions': {'EXT_texture_webp': {'source': i}}} for i in range(4)], 'samplers': [{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 33071, 'wrapT': 33071}],
         'materials': [{'name': 'govde', 'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicRoughnessTexture': {'index': 2}}, 'normalTexture': {'index': 1}},
                       {'name': 'yuzgec', 'alphaMode': 'BLEND', 'doubleSided': True, 'pbrMetallicRoughness': {'baseColorTexture': {'index': 3}, 'metallicFactor': 0, 'roughnessFactor': .4}}],
         'buffers': [{'byteLength': len(ik)}], 'extensionsUsed': ['KHR_mesh_quantization', 'EXT_texture_webp'], 'extensionsRequired': ['KHR_mesh_quantization', 'EXT_texture_webp']}
    t = json.dumps(j, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4)
    with open(f'{cikti}/{ad}.glb', 'wb') as f: f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(t) + len(ik)) + struct.pack('<I4s', len(t), b'JSON') + t + struct.pack('<I4s', len(ik), b'BIN\0') + ik)
    print(f'TK {ad}: {sum(len(u) for u in b.uc + b.fu)} ucgen, {os.path.getsize(f"{cikti}/{ad}.glb") // 1024} KB', flush=True)


# Yuzgec dokusu yerlesimi (1024 x 1024): x0, y0, x1, y1
KUY, SIR, ANA, KAR, GOG, YAG = (0, 0, 1, .5), (0, .5, .5, .75), (.5, .5, 1, .75), (0, .75, .33, 1), (.33, .75, .67, 1), (.67, .75, 1, 1)


def yuzgec_doku(islevler):
    o = np.zeros((1024, 1024, 4))
    for (x0, y0, x1, y1), f in islevler.items():
        x0, y0, x1, y1 = [int(round(k * 1024)) for k in (x0, y0, x1, y1)]; a, t = bolge_izgara(None, x1 - x0, y1 - y0); o[y0:y1, x0:x1] = f(a, t)
    return o


def saydam(a, t, N, renk, isin_renk, zar=.28, cizgi=.75, dis=.05, sac=0, kalin=.1, dip=None, dip_boy=.12):
    """Genel yuzgec: saydam zar + belirgin isinlar."""
    k = isin(a, t, N, kalin); c = kar(np.ones(a.shape + (3,)) * renk, isin_renk, k * .85); al = (zar + (cizgi - zar) * k) * kenar(a, t, N, dis, sac) * (1 - .25 * t)
    if dip is not None: z = 1 - yumusak(dip_boy * .25, dip_boy, t + .03 * np.sin(a * N * 6.28)); c = kar(c, dip, z); al = np.maximum(al, z)
    return np.dstack([c, al])


def sirt_taban(b, u0, u1, n, V=1.0): U = np.linspace(u0, u1, n); return b.nokta(U, np.full(n, V)) * [1, 1, 0]


def yonler(n, aci0, aci1, boylar, z=0):
    """aci: derece; 0 = geriye (-x), 90 = yukari."""
    a = np.radians(np.linspace(aci0, aci1, n)); b = ara(np.linspace(0, 1, len(boylar)), boylar, np.linspace(0, 1, n)); return np.stack([-np.cos(a) * b, np.sin(a) * b, np.full(n, z) * b], 1)


def cift(b, U, V, n, gen, aci0, aci1, boylar, bolge, ac, m=8, **k):
    """Cift yuzgec (gogus, karin): govdenin iki yaninda; ac = yana acilma."""
    for yan in (1, -1):
        c = b.nokta(U, V, yan); B = c + np.stack([np.linspace(gen / 2, -gen / 2, n), np.linspace(.15 * gen, -.15 * gen, n), np.zeros(n)], 1); D = yonler(n, aci0, aci1, boylar); D[:, 2] = yan * ac * np.linalg.norm(D[:, :2], axis=1); b.yuzgec(B, D, bolge, m, **k)


def kuyruk(b, n, aci, boylar, m=16, tab=.92, **k):
    us, al, _, o = [x[0] for x in b.kesit(np.array([.985]))]; y = np.linspace(us * tab, -al * tab, n) + o; B = np.stack([np.full(n, -.485 * b.L) - .02 * b.L * (1 - np.linspace(-1, 1, n) ** 2), y, np.zeros(n)], 1)
    b.yuzgec(B, yonler(n, aci, -aci, boylar), KUY, m, **k)


def ortak(b, pb, solungac=.215, agiz=.012, ag_v=.5):
    U, V, S, Y, g = b.doku_alani(); h, kn = pul(S, Y, pb, U); bas = 1 - yumusak(solungac - .02, solungac + .05, U + .05 * (V - .45) ** 2 * 4); h = h * (1 - bas); kn = kn * (1 - bas)
    # solungac kapagi: hilal bicimli kabarik kenar + arkasinda golge; agiz cizgisi
    e = U - (solungac - .25 * (V - .45) ** 2); kapak = np.where((V > .12) & (V < .82), 1, 0) * yumusak(.12, .22, V) * (1 - yumusak(.72, .82, V)); golge = np.exp(-(np.clip(e, -.002, 1) / .009) ** 2) * (e > -.003) * kapak; kabar = np.exp(-(np.clip(-e, 0, 1) / .035) ** 1.5) * (e < 0) * kapak
    agz = np.exp(-((V - ag_v - U * .6) / .02) ** 2) * (1 - yumusak(.03, .05, U)); yan = np.exp(-(Y / (pb * .13)) ** 2) * (U > solungac + .03)
    H_ = pb * .11 * h - pb * .1 * kn + b.L * .006 * kabar - b.L * .004 * golge - b.L * .004 * agz - pb * .05 * yan
    return U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_


def bitir(b, g, renk, H_, puruz, metal, goz, gecici, cikti, yz, biyik='#d8b8a0'):
    n = np.ones((H, W, 3)) * [.5, .5, 1]; n[:GH] = normal_yap(H_, b.L / W, np.maximum(g, b.L * .02)[None] / GH); r = np.zeros((H, W, 3)); r[:GH] = renk; r[GH:, :128] = goz; r[GH:, 128:256] = hx(biyik)
    o = np.zeros((H, W, 3)); o[..., 0] = 1; o[:GH, :, 1] = puruz; o[:GH, :, 2] = metal; o[GH:, :128, 1] = .06; o[GH:, 128:, 1] = .6; yaz(b, None, r, n, o, yz, gecici, cikti)


# ================= turler =================
def neon(ge, ci):
    b = Balik('neon', 2.9, [0, .04, .1, .2, .33, .5, .65, .8, .92, 1], [.036, .056, .083, .117, .137, .132, .106, .071, .051, .054], [.034, .054, .085, .124, .147, .138, .103, .064, .046, .05], [.034, .046, .061, .073, .075, .067, .051, .034, .023, .018], q=.85, burun=.055)
    b.govde_ag(); b.goz(.088, .56, .108)
    kuyruk(b, 25, 38, [.72, .62, .4, .34, .4, .62, .72], dalga=.02, sik=1)
    b.yuzgec(sirt_taban(b, .46, .58, 11), yonler(11, 68, 32, [.55, .6, .5, .34, .24]), SIR, 9, dalga=.02); b.yuzgec(sirt_taban(b, .62, .86, 17, 0), yonler(17, -62, -30, [.42, .44, .3, .22, .17]), ANA, 9, dalga=.02)
    b.yuzgec(sirt_taban(b, .82, .86, 5), yonler(5, 50, 12, [.16, .2, .15]), YAG, 5); cift(b, .46, .07, 7, .12, -62, -30, [.36, .4, .26], KAR, .3); cift(b, .25, .28, 9, .08, -28, 6, [.36, .4, .28], GOG, .75)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 36, .2, ag_v=.47); n = alacali(U, V, (14, 9), 3)
    c = kar(np.ones(U.shape + (3,)) * hx('#d9e2e4'), hx('#f7f4ee'), 1 - yumusak(.05, .3, V))
    sir = yumusak(.64, .74, V + n * .02); c = kar(c, kar(np.ones(U.shape + (3,)) * hx('#5d6438'), hx('#343a20'), yumusak(.78, 1, V)), sir)
    kir = yumusak(.40, .54, U + (V - .3) * .1 + n * .05) * (1 - yumusak(.5, .56, V + (U - .5) * .02)); c = kar(c, kar(np.ones(U.shape + (3,)) * hx('#f01026'), hx('#b80618'), yumusak(.3, .05, V)), kir)
    mer = .615 - .03 * U; gen = .078 * (1 - yumusak(.62, .87, U) * .85) * yumusak(.03, .12, U); ser = np.exp(-(np.abs(V - mer) / np.maximum(gen, 1e-3)) ** 3.2) * (1 - yumusak(.84, .88, U)); par = kar(np.ones(U.shape + (3,)) * hx('#00a2ff'), hx('#38ffe9'), np.clip(.5 + (V - mer) * 7 + n * .5, 0, 1)); c = kar(c, par, np.clip(ser * 1.05, 0, 1))
    c = c * (1 - .28 * kn * (1 - ser * .6))[..., None] * (1 + .12 * h)[..., None]; c = kar(c, hx('#bcd0d6'), kabar * .5 * (V < .55)); c = kar(c, hx('#2b3030'), np.clip(golge * .6 + agz * .8, 0, 1)); c = kar(c, hx('#4a5030'), bas * yumusak(.68, .8, V) * .6)
    p, i = hx('#dfe9ea'), hx('#ffffff'); y = yuzgec_doku({KUY: lambda a, t: np.dstack([kar(saydam(a, t, 18, p, i, .16, .6)[..., :3], hx('#f0394a'), (1 - yumusak(0, .4, t)) * .7), saydam(a, t, 18, p, i, .16, .6, dip=p, dip_boy=.2)[..., 3]]), SIR: lambda a, t: saydam(a, t, 9, p, i, .14, .5), ANA: lambda a, t: saydam(a, t, 17, p, i, .15, .5), KAR: lambda a, t: saydam(a, t, 7, p, i, .14, .5), GOG: lambda a, t: saydam(a, t, 9, p, i, .08, .32), YAG: lambda a, t: saydam(a, t, 4, p, i, .25, .4)})
    bitir(b, g, c, H_, np.clip(.36 - .16 * ser - .06 * (V < .5) + .1 * kn, .12, 1), np.clip(.62 * ser + .42 * (1 - sir) * (1 - kir) * (1 - bas * .3), 0, .8), goz_dokusu('#b9c7cc', '#27d8ff'), ge, ci, y)


def lepistes(ge, ci):
    b = Balik('lepistes', 2.4, [0, .04, .1, .2, .33, .5, .65, .8, .92, 1], [.026, .042, .06, .08, .094, .092, .079, .067, .061, .062], [.034, .056, .082, .107, .119, .106, .077, .061, .056, .057], [.036, .05, .064, .074, .076, .065, .05, .038, .029, .022], [.022, .016, .008, 0, 0, 0, 0, 0, 0, 0], burun=.05)
    b.govde_ag(); b.goz(.095, .6, .115)
    kuyruk(b, 45, 40, [1.75, 1.95, 1.9, 1.82, 1.9, 1.95, 1.75], 24, dalga=.075, sik=1.7)
    b.yuzgec(sirt_taban(b, .5, .62, 13), yonler(13, 52, 14, [.7, 1.15, 1.35, 1.1, .7]), SIR, 14, kivrim=(0, .12, 0), dalga=.06, sik=1); b.yuzgec(sirt_taban(b, .56, .62, 7, 0), yonler(7, -40, -16, [.3, .5, .42]), ANA, 7); cift(b, .42, .07, 7, .09, -58, -28, [.3, .36, .26], KAR, .3); cift(b, .26, .42, 9, .1, -20, 24, [.42, .48, .36], GOG, .8)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 27, .21, ag_v=.62); n = alacali(U, V, (9, 5), 4); n2 = alacali(U, V, (20, 11), 9)
    c = kar(np.ones(U.shape + (3,)) * hx('#c9c6a2'), hx('#eef0e6'), 1 - yumusak(.1, .42, V)); c = kar(c, hx('#6f6d45'), yumusak(.72, .95, V)); ark = yumusak(.42, .7, U + n * .12); c = kar(c, kar(np.ones(U.shape + (3,)) * hx('#ff7a12'), hx('#ffb61e'), np.clip(.5 + n2, 0, 1)), ark * .92)
    tur = np.clip(yumusak(.08, .3, n + .25 * np.exp(-((U - .4) / .12) ** 2)) * (1 - yumusak(.74, .84, V)) * (U > .24), 0, 1); c = kar(c, hx('#1fd3c4'), tur * .75); lk = yumusak(.16, .3, n2 - .1 + .35 * np.exp(-(((U - .56) / .035) ** 2 + ((V - .56) / .1) ** 2)) + .3 * np.exp(-(((U - .8) / .04) ** 2 + ((V - .42) / .1) ** 2))); c = kar(c, hx('#0d0f1c'), lk * .92)
    c = c * (1 - .3 * kn)[..., None] * (1 + .12 * h)[..., None]; c = kar(c, hx('#d8dfe0'), kabar * .45); c = kar(c, hx('#38371f'), np.clip(golge * .6 + agz * .8, 0, 1))
    def kuy(a, t):
        k = isin(a, t, 30, .11); z = alacali(a, t, (13, 7), 6); ben = yumusak(.05, .16, z + .1 * np.sin(t * 9)) * yumusak(.05, .2, t) * (1 - yumusak(.86, .95, t)); q = kar(np.ones(a.shape + (3,)) * hx('#ff6a00'), hx('#ffb400'), yumusak(.1, .8, t + z * .3)); q = kar(q, hx('#f2420a'), yumusak(.9, .6, np.abs(a - .5) * 2) * 0 + .35 * yumusak(.8, 1, t)); q = kar(q, hx('#12121f'), ben * .93); q = kar(q, hx('#ffe9a0'), k * .22 * (1 - ben)); return np.dstack([q, np.maximum(.86 + .1 * k + .08 * ben, 1 - yumusak(.02, .12, t)) * kenar(a, t, 30, .035, .03)])
    def sr(a, t):
        k = isin(a, t, 9, .1); z = alacali(a, t, (6, 5), 8); ben = yumusak(.08, .18, z); q = kar(kar(np.ones(a.shape + (3,)) * hx('#ff8c00'), hx('#12121f'), ben * .9), hx('#fff0b0'), k * .2); return np.dstack([q, (.8 + .18 * k) * kenar(a, t, 9, .06, .04)])
    p, i = hx('#eef0dc'), hx('#ffffff'); y = yuzgec_doku({KUY: kuy, SIR: sr, ANA: lambda a, t: saydam(a, t, 6, hx('#ffcf70'), i, .25, .55), KAR: lambda a, t: saydam(a, t, 6, p, i, .14, .5), GOG: lambda a, t: saydam(a, t, 10, p, i, .07, .3)})
    bitir(b, g, c, H_, np.clip(.34 - .1 * tur + .1 * kn, .14, 1), np.clip(.35 * (1 - lk) * (1 - bas * .3) + .25 * tur, 0, .7), goz_dokusu('#d8cf9a', '#f2e6a0'), ge, ci, y)


def koridoras(ge, ci):
    b = Balik('koridoras', 3.7, [0, .04, .1, .2, .33, .46, .62, .78, .92, 1], [.055, .088, .13, .182, .216, .2, .154, .108, .08, .078], [.066, .086, .102, .115, .12, .11, .094, .074, .064, .064], [.062, .086, .107, .127, .133, .117, .088, .058, .039, .028], [-.03, -.02, -.008, 0, 0, 0, 0, .004, .006, .006], p=1.0, q=.72, burun=.07)
    b.govde_ag(); b.goz(.165, .67, .135, .4)
    kuyruk(b, 25, 36, [.95, .86, .62, .55, .62, .86, .95], dalga=.02, sik=1)
    b.yuzgec(sirt_taban(b, .33, .47, 13), yonler(13, 78, 36, [.9, 1.05, .8, .5, .34]), SIR, 10, kivrim=(.05, .03, 0), dalga=.02); b.yuzgec(sirt_taban(b, .74, .8, 6), yonler(6, 48, 14, [.3, .34, .22]), YAG, 6); b.yuzgec(sirt_taban(b, .7, .78, 9, 0), yonler(9, -58, -26, [.5, .52, .36]), ANA, 8)
    cift(b, .5, .1, 9, .2, -48, -18, [.5, .55, .4], KAR, .7); cift(b, .25, .2, 11, .22, -34, 4, [.78, .8, .5], GOG, .95)
    for yan in (1, -1):
        for dy, boy, x in ((-.02, .5, .49), (-.05, .42, .478), (-.065, .3, .462)): b.biyik((x * b.L, -.03 * b.L + dy * b.L, yan * .02 * b.L), (.35, -.55, yan * .5), boy, .03, (-.35, -.1, yan * .25))
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, _ = ortak(b, b.L / 24, .27, ag_v=.2); n = alacali(U, V, (16, 9), 5); n2 = alacali(U, V, (46, 26), 7)
    zir = yumusak(.28, .33, U); k = (U - .3) * 34 + 2.2 * np.abs(V - .5) * (1 + .0 * U); fr = k - np.floor(k); dik = np.exp(-(np.minimum(fr, 1 - fr) / .075) ** 2) * zir; ort_ = np.exp(-((V - .5) / .012) ** 2) * zir; plaka = zir * (fr * .8)     # iki sira kemik plaka
    H_ = b.L * (.0045 * plaka - .004 * dik - .005 * ort_ + .006 * kabar - .005 * golge) + n2 * b.L * .0006
    c = kar(np.ones(U.shape + (3,)) * hx('#e6bfa2'), hx('#f6e6d8'), 1 - yumusak(.12, .42, V)); c = kar(c, hx('#c8977a'), yumusak(.7, 1, V) * .75); c = kar(c, hx('#9fc0a8'), kabar * .55 + .12 * plaka); c = c * (1 + n * .16)[..., None]; c = kar(c, hx('#8a6450'), np.clip(dik * .5 + ort_ * .45, 0, 1)); c = kar(c, hx('#7a5a48'), yumusak(.2, .34, n2) * .35)
    goz_ = np.exp(-((U - .155 + (V - .68) * .06) / (.052 + .02 * (V > .68))) ** 4) * yumusak(.42, .54, V + n * .04); kuy_ = yumusak(.875, .915, U + n * .02 - ((V - .5) * 2) ** 2 * .02); srt = np.exp(-((U - .4) / .085) ** 4) * yumusak(.8, .9, V + n * .03); c = kar(c, hx('#17130f'), np.clip(goz_ + kuy_ + srt, 0, 1) * .95); c = kar(c, hx('#5a4033'), np.clip(golge * .7 + agz * .6, 0, 1))
    p, i = hx('#f2e2d4'), hx('#fffaf2'); siy = hx('#15110e')
    def sr(a, t): q = saydam(a, t, 8, siy, hx('#3a2f28'), .78, .95, .05); q[..., 3] *= 1 - .75 * yumusak(.75, 1, t + (a - .5) * .3); return q
    def kk(a, t): q = saydam(a, t, 16, p, i, .22, .62); bn = np.exp(-(((t * 6) % 1 - .5) / .16) ** 2) * isin(a, t, 16, .16) * .55; q[..., :3] = kar(kar(q[..., :3], hx('#6a5548'), bn), siy, 1 - yumusak(.03, .2, t)); q[..., 3] = np.maximum(q[..., 3], (1 - yumusak(.03, .2, t)) * .98); return q
    y = yuzgec_doku({KUY: kk, SIR: sr, ANA: lambda a, t: saydam(a, t, 7, p, i, .2, .6), KAR: lambda a, t: saydam(a, t, 7, p, i, .2, .6), GOG: lambda a, t: saydam(a, t, 9, p, i, .22, .65), YAG: lambda a, t: saydam(a, t, 3, siy, siy, .55, .8)})
    bitir(b, g, c, H_, np.clip(.42 - .1 * plaka + .1 * dik, .2, 1), np.clip(.2 * plaka + .3 * kabar, 0, .5) * (1 - np.clip(goz_ + kuy_ + srt, 0, 1)), goz_dokusu('#a8763c', '#d9a650'), ge, ci, y, '#e3bda4')


def betta(ge, ci):
    b = Balik('beta', 4.9, [0, .04, .1, .2, .33, .5, .65, .8, .92, 1], [.034, .058, .09, .13, .154, .15, .128, .1, .08, .074], [.044, .08, .118, .152, .166, .158, .134, .106, .084, .076], [.042, .066, .09, .108, .11, .096, .072, .05, .034, .024], [.026, .02, .01, 0, 0, 0, 0, 0, 0, 0], burun=.05)
    b.govde_ag(70, 30); b.goz(.1, .6, .155, .36)
    kuyruk(b, 97, 77, [3.3, 3.9, 4.4, 4.6, 4.6, 4.7, 4.6, 4.2, 3.6], 34, dalga=.085, sik=5)
    b.yuzgec(sirt_taban(b, .5, .76, 41), yonler(41, 72, 18, [1.6, 2.7, 3.2, 3.1, 2.5]), SIR, 24, kivrim=(0, .22, 0), dalga=.06, sik=2.4); b.yuzgec(sirt_taban(b, .36, .95, 61, 0), yonler(61, -80, -26, [1.0, 2.0, 2.9, 3.6, 3.9]), ANA, 26, kivrim=(0, -.2, 0), dalga=.06, sik=3.2)
    cift(b, .3, .05, 7, .1, -74, -58, [2.0, 2.6, 1.7], KAR, .14, 16, kivrim=(.18, 0, 0), dalga=.03, sik=.5); cift(b, .27, .42, 13, .18, -34, 26, [.8, .95, .7], GOG, .85)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 29, .235, ag_v=.63); n = alacali(U, V, (9, 6), 3); n2 = alacali(U, V, (24, 14), 5)
    c = kar(np.ones(U.shape + (3,)) * hx('#0c1f7a'), hx('#1c4fe0'), np.clip(.5 + n * 1.2, 0, 1)); c = kar(c, hx('#0a1036'), bas * .72 + .25 * yumusak(.8, 1, V)); parl = np.clip(h * 1.1, 0, 1) * (1 - bas) * (1 - kn); c = kar(c, hx('#46c8ff'), parl * .6 * np.clip(.75 + n2, 0, 1)); c = c * (1 - .5 * kn)[..., None]; c = kar(c, hx('#2a62c8'), kabar * .6 * (.7 + n2)); c = kar(c, hx('#04060f'), np.clip(golge * .75 + agz * .8, 0, 1))
    def fin(N, kir, sac):
        def f(a, t):
            k = isin(a, t, N, .13, .3, .62); z = alacali(a, t, (N * .25, 5), 7); q = kar(np.ones(a.shape + (3,)) * hx('#0a1f96'), hx('#1257e6'), np.clip(.3 + z * .9 + .3 * t, 0, 1)); q = kar(q, hx('#0a1a66'), 1 - yumusak(0, .25, t)); q = kar(q, hx('#58d4ff'), k * (.12 + .38 * yumusak(.2, .9, t))); q = kar(q, hx('#c01236'), kir * yumusak(.55, .1, t + z * .4)); q = kar(q, hx('#dff2ff'), yumusak(.955, .985, t) * .5)
            return np.dstack([q, np.maximum(.86 + .12 * k - .2 * yumusak(.55, 1, t), 1 - yumusak(.02, .1, t)) * kenar(a, t, N, .03, sac)])
        return f
    y = yuzgec_doku({KUY: fin(34, .35, .05), SIR: fin(16, .1, .05), ANA: fin(26, .3, .06), KAR: fin(4, .8, .05), GOG: lambda a, t: saydam(a, t, 12, hx('#9cc4ff'), hx('#ffffff'), .1, .4)})
    bitir(b, g, c, H_, np.clip(.36 - .14 * parl + .12 * kn, .14, 1), np.clip(.55 * parl + .15, 0, .75) * (1 - bas * .6), goz_dokusu('#2a4a8a', '#63b8ff', bebek=.5), ge, ci, y)


def benek(x, y, adim, r0, r1, tohum=1, kay=.32):
    """Yaricapi degisen, duzensiz aralikli yuvarlak benekler (0..1)."""
    q = np.random.default_rng(tohum).random((64, 64, 3)); gx, gy = x / adim, y / adim; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); o = np.zeros(np.broadcast(x, y).shape)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            k = q[(ix + i) % 64, (iy + j) % 64]; d = np.hypot(gx - (ix + i + .5 + (k[..., 0] - .5) * 2 * kay), gy - (iy + j + .5 + (k[..., 1] - .5) * 2 * kay)); r = r0 + (r1 - r0) * k[..., 2]; o = np.maximum(o, 1 - yumusak(r * .72, r, d))
    return o


def duz(U, r): return np.ones(U.shape + (3,)) * hx(r)


def japon(ge, ci):
    b = Balik('japon', 6.6, [0, .04, .1, .2, .33, .48, .64, .8, .92, 1], [.075, .125, .18, .243, .29, .292, .238, .152, .092, .08], [.07, .12, .184, .256, .306, .31, .25, .145, .078, .068], [.082, .122, .16, .2, .222, .212, .16, .092, .048, .032], burun=.085)
    b.govde_ag(66, 30); b.goz(.12, .6, .25, .42)
    us, al, _, o = [x[0] for x in b.kesit(np.array([.985]))]; n = 33                       # cift kuyruk: iki ayri yelpaze, asagi suzulur
    for yan in (1, -1):
        y = np.linspace(us * .9, -al * .9, n) + o; B = np.stack([np.full(n, -.482 * b.L), y, np.full(n, yan * .035 * b.L)], 1); b.yuzgec(B, yonler(n, 34, -66, [3.5, 3.7, 3.1, 2.4, 2.5, 3.5, 4.2, 3.7], yan * .34), KUY, 24, kivrim=(-.12, .3, yan * .22), dalga=.06, sik=2.2, faz=yan)
    b.yuzgec(sirt_taban(b, .34, .76, 31), yonler(31, 76, 20, [1.5, 2.35, 2.2, 1.75, 1.3, .95]), SIR, 16, kivrim=(0, .1, 0), dalga=.035, sik=1.6)
    for yan in (1, -1): B = sirt_taban(b, .77, .87, 11, 0); B[:, 2] = yan * .05 * b.L; b.yuzgec(B, yonler(11, -66, -34, [1.1, 1.5, 1.1], yan * .22), ANA, 11, dalga=.04, sik=1)
    cift(b, .42, .1, 13, .38, -72, -34, [1.4, 1.75, 1.2], KAR, .42, 12, dalga=.03, sik=1); cift(b, .265, .24, 13, .34, -44, 0, [1.2, 1.45, 1.0], GOG, .8, 11, dalga=.03, sik=1)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 23, .235, ag_v=.5); n = alacali(U, V, (6, 4), 11); n2 = alacali(U, V, (30, 18), 5)
    c = kar(duz(U, '#ff8a1c'), hx('#ffd08a'), 1 - yumusak(.1, .4, V + n * .06)); c = kar(c, hx('#ee4a08'), yumusak(.55, .92, V + n * .12)); c = kar(c, hx('#ff6a10'), np.clip(n2 * .8 + .1, 0, .4))
    parl = np.clip(h * 1.1, 0, 1) * (1 - bas) * (1 - kn); c = kar(c, hx('#ffdf9a'), parl * .42 * np.clip(.8 + n2, 0, 1)); c = c * (1 - .42 * kn)[..., None] * (1 + .1 * h)[..., None]
    c = kar(c, hx('#ffe0a4'), kabar * .5); c = kar(c, hx('#ffc070'), bas * (1 - yumusak(.3, .6, V)) * .5); c = kar(c, hx('#7a2404'), np.clip(golge * .65 + agz * .8, 0, 1))
    p, i, d = hx('#ff8a30'), hx('#ffd9a8'), hx('#f9691a')
    def f(N, zar=.62, sac=.03):
        def w(a, t): q = saydam(a, t, N, p, i, zar, .82, .05, sac, dip=d, dip_boy=.3); q[..., :3] = kar(q[..., :3], hx('#fff0dc'), yumusak(.6, 1, t) * .4); return q
        return w
    bitir(b, g, c, H_, np.clip(.34 - .13 * parl + .12 * kn, .14, 1), np.clip(.5 * parl + .22 + .2 * kabar, 0, .75), goz_dokusu('#e0a23a', '#f6cf6a', '#5a2408', .5), ge, ci, yuzgec_doku({KUY: f(30, .64, .05), SIR: f(18), ANA: f(8), KAR: f(9), GOG: f(12, .34)}))


def melek(ge, ci):
    b = Balik('melek', 5.6, [0, .04, .1, .2, .33, .48, .64, .8, .92, 1], [.04, .1, .185, .31, .425, .46, .375, .2, .104, .092], [.04, .09, .17, .305, .43, .465, .375, .195, .1, .086], [.036, .06, .084, .108, .118, .106, .08, .05, .03, .02], q=.95, burun=.045)
    b.govde_ag(66, 34); b.goz(.125, .575, .2, .3)
    kuyruk(b, 29, 24, [3.6, 2.5, 2.05, 1.9, 1.9, 2.05, 2.5, 3.6], 20, dalga=.018, sik=1)
    b.yuzgec(sirt_taban(b, .36, .93, 57), yonler(57, 74, 16, [.4, .8, 1.3, 2.1, 3.5, 5.6, 4.2, 2.7, 1.9, 1.4, 1.1, .8]), SIR, 26, kivrim=(.1, .3, 0), dalga=.012, sik=1.2)
    b.yuzgec(sirt_taban(b, .42, .93, 57, 0), yonler(57, -76, -16, [.4, .9, 1.5, 2.4, 4.0, 6.3, 4.6, 2.8, 1.9, 1.4, 1.1, .8]), ANA, 26, kivrim=(.1, -.3, 0), dalga=.012, sik=1.2)
    cift(b, .315, .03, 5, .1, -80, -79, [5.6, 5.3, 4.2], KAR, .05, 22, kivrim=(.55, 0, 0), dalga=.012, sik=.4, esnek=.7); cift(b, .29, .43, 11, .3, -26, 18, [1.1, 1.35, 1.0], GOG, .5)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 36, .25, ag_v=.5); n = alacali(U, V, (7, 5), 6); n2 = alacali(U, V, (26, 20), 9); v = (V - .5) * 2
    c = kar(duz(U, '#dfe5e6'), hx('#f8f8f4'), 1 - yumusak(.1, .5, V)); c = kar(c, hx('#b9b48c'), yumusak(.66, .98, V + n * .05) * .8); c = kar(c, hx('#caa85c'), yumusak(.6, .9, V) * (1 - yumusak(.12, .34, U)) * .6)
    parl = np.clip(h, 0, 1) * (1 - bas) * (1 - kn); c = kar(c, hx('#f2fbff'), parl * .45); c = kar(c, hx('#9cc8d8'), np.clip(n2 * .7, 0, .3) * (V > .3)); c = c * (1 - .24 * kn)[..., None]
    def bant(m, w): return np.exp(-(np.abs(U - m + n2 * .008) / w) ** 3.4)
    bnt = np.clip(bant(.122 + .055 * np.clip(v, 0, 1) - .02 * v, .021) * (np.abs(v) < 1.1) + bant(.355 - .02 * v * v, .036) + bant(.655 + .04 * np.abs(v), .05) + bant(.96, .034) + bant(.51, .011) * yumusak(.55, .9, V) * .45, 0, 1)
    c = kar(c, hx('#15171a'), bnt * (.93 - .12 * parl)); c = kar(c, hx('#eef4f4'), kabar * .4 * (1 - bnt)); c = kar(c, hx('#4a4a40'), np.clip(golge * .5 + agz * .8, 0, 1))
    p, i, k_ = hx('#d8dcd2'), hx('#ffffff'), hx('#15171a')
    def dik(N, m0, w0):
        def f(a, t): q = saydam(a, t, N, p, i, .3, .72, .02, .02, dip=hx('#cfd4cc'), dip_boy=.12); z = np.exp(-(np.abs(a - m0 + .06 * t) / w0) ** 3) * .92 + .32 * np.exp(-(np.abs(a - .2) / .09) ** 2); y = yumusak(.05, .2, np.abs(((t * 5 + a * 3) % 1) - .5)) * 0 + 1; q[..., :3] = kar(q[..., :3], k_, z * y); q[..., 3] = np.maximum(q[..., 3], z * .93 * kenar(a, t, N, .02, .02)); return q
        return f
    def ku(a, t): q = saydam(a, t, 18, p, i, .2, .62, .03, dip=k_, dip_boy=.16); z = np.exp(-((t - .5) / .07) ** 2) * .35 * isin(a, t, 18, .2) + .4 * yumusak(.42, .5, np.abs(a - .5)); q[..., :3] = kar(q[..., :3], hx('#3a3d40'), z); return q
    bitir(b, g, c, H_, np.clip(.3 - .1 * parl + .1 * kn + .1 * bnt, .14, 1), np.clip((.5 * parl + .28) * (1 - bnt), 0, .75), goz_dokusu('#d2551e', '#f0a02c'), ge, ci, yuzgec_doku({KUY: ku, SIR: dik(30, .5, .12), ANA: dik(30, .48, .12), KAR: lambda a, t: saydam(a, t, 2, hx('#e9efec'), i, .72, .92), GOG: lambda a, t: saydam(a, t, 11, p, i, .06, .28)}))


def kilic(ge, ci):
    b = Balik('kilic', 5.4, [0, .04, .1, .2, .33, .5, .65, .8, .92, 1], [.034, .05, .07, .095, .118, .122, .104, .083, .074, .076], [.046, .066, .09, .114, .126, .114, .092, .076, .07, .07], [.032, .046, .06, .074, .079, .07, .055, .041, .031, .022], [.02, .015, .008, 0, 0, 0, 0, 0, 0, 0], burun=.06)
    b.govde_ag(); b.goz(.105, .6, .18, .36)
    kuyruk(b, 29, 25, [1.35, 1.5, 1.6, 1.6, 1.6, 1.58, 1.5], 14, dalga=.025, sik=1.2)
    us, al, _, o = [x[0] for x in b.kesit(np.array([.985]))]; n = 9; B = np.stack([np.full(n, -.488 * b.L), np.linspace(-al * .3, -al * .98, n) + o, np.zeros(n)], 1)   # kilic: alt isinlar uzar ve sivrilir
    U_ = np.array([-.488 * b.L - 4.3, -al * 1.9, 0]) + np.stack([np.linspace(.9, 0, n) ** .5 * .9, np.linspace(.1, 0, n), np.zeros(n)], 1); b.yuzgec(B, U_ - B, YAG, 24, kivrim=(0, -.16, 0), esnek=.55)
    b.yuzgec(sirt_taban(b, .42, .62, 17), yonler(17, 72, 26, [1.1, 1.5, 1.4, 1.1, .8]), SIR, 12, kivrim=(0, .06, 0), dalga=.04, sik=1); b.yuzgec(sirt_taban(b, .56, .6, 5, 0), yonler(5, -30, -14, [.55, .85, .6]), ANA, 7)
    cift(b, .4, .07, 7, .16, -56, -26, [.6, .8, .5], KAR, .35); cift(b, .25, .42, 11, .17, -22, 22, [.8, .95, .7], GOG, .8)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 29, .215, ag_v=.64); n = alacali(U, V, (8, 5), 7); n2 = alacali(U, V, (26, 14), 3)
    c = kar(duz(U, '#f4401a'), hx('#ff9a5c'), 1 - yumusak(.08, .36, V + n * .05)); c = kar(c, hx('#b8200c'), yumusak(.68, .98, V + n * .08) * .85); parl = np.clip(h, 0, 1) * (1 - bas) * (1 - kn); c = kar(c, hx('#ffb27a'), parl * .32 * np.clip(.8 + n2, 0, 1))
    ser = np.exp(-(np.abs(V - .53) / .035) ** 2.4) * yumusak(.14, .24, U); c = kar(c, hx('#8e1408'), ser * .62); c = kar(c, hx('#ffd6a0'), np.exp(-(np.abs(V - .605) / .022) ** 2) * yumusak(.24, .34, U) * .38); c = c * (1 - .4 * kn)[..., None] * (1 + .1 * h)[..., None]
    c = kar(c, hx('#ffc090'), kabar * .45); c = kar(c, hx('#4c0c04'), np.clip(golge * .65 + agz * .8, 0, 1))
    p, i, d = hx('#ff6a34'), hx('#ffc9a0'), hx('#f0441c')
    def kl(a, t): q = kar(duz(a, '#ff7a1e'), hx('#ffc24a'), yumusak(.2, .55, a) * (1 - yumusak(.6, .8, a)) * .8); q = kar(q, hx('#14100e'), yumusak(.66, .76, a) + .55 * (1 - yumusak(.06, .16, a)) * yumusak(.2, .4, t)); k = isin(a, t, 4, .12); return np.dstack([kar(q, i, k * .16), np.full(a.shape, .96)])
    def sr(a, t): q = saydam(a, t, 12, p, i, .62, .85, .05, .03, dip=d); z = benek(a * 12, t * 7, 1.0, .1, .34, 4) * .7 * yumusak(.1, .3, t); q[..., :3] = kar(q[..., :3], hx('#a01c08'), z); q[..., 3] = np.maximum(q[..., 3], z * .8 * kenar(a, t, 12, .05, .03)); return q
    bitir(b, g, c, H_, np.clip(.33 - .11 * parl + .1 * kn, .14, 1), np.clip(.36 * parl + .16, 0, .6), goz_dokusu('#d9b48a', '#f0d8a0', '#2a0c06'), ge, ci, yuzgec_doku({KUY: lambda a, t: saydam(a, t, 18, p, i, .62, .85, .04, .02, dip=d, dip_boy=.3), SIR: sr, YAG: kl, ANA: lambda a, t: saydam(a, t, 4, p, i, .5, .85), KAR: lambda a, t: saydam(a, t, 6, p, i, .35, .75), GOG: lambda a, t: saydam(a, t, 11, hx('#ffb089'), i, .08, .34)}))


def prenses(ge, ci):
    b = Balik('prenses', 6.4, [0, .04, .1, .2, .33, .48, .64, .8, .92, 1], [.04, .068, .104, .146, .17, .166, .138, .1, .078, .076], [.042, .066, .094, .126, .145, .138, .112, .082, .066, .064], [.046, .068, .088, .106, .112, .1, .077, .05, .031, .022], burun=.06)
    b.govde_ag(); b.goz(.135, .63, .2, .36)
    kuyruk(b, 29, 23, [1.6, 1.5, 1.42, 1.38, 1.42, 1.5, 1.6], 14, dalga=.02, sik=1)
    b.yuzgec(sirt_taban(b, .27, .87, 49), yonler(49, 70, 12, [.45, .85, .95, 1.0, 1.05, 1.1, 1.3, 1.75, 1.1]), SIR, 13, dalga=.014, sik=2); b.yuzgec(sirt_taban(b, .64, .87, 21, 0), yonler(21, -66, -12, [.6, .85, 1.1, 1.6, .9]), ANA, 12, dalga=.015, sik=1)
    cift(b, .36, .08, 9, .2, -56, -26, [1.5, 1.2, .6], KAR, .3, 11); cift(b, .285, .38, 13, .24, -30, 16, [1.15, 1.35, 1.0], GOG, .7, 10)
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, H_ = ortak(b, b.L / 29, .255, ag_v=.46); n = alacali(U, V, (7, 5), 8); n2 = alacali(U, V, (26, 15), 4)
    c = kar(duz(U, '#ffd20a'), hx('#fff0a0'), 1 - yumusak(.08, .36, V + n * .05)); c = kar(c, hx('#f2a800'), yumusak(.62, .96, V + n * .1) * .75); parl = np.clip(h, 0, 1) * (1 - bas) * (1 - kn); c = kar(c, hx('#fff2a8'), parl * .32); c = c * (1 - np.array([.22, .34, .5]) * kn[..., None]) * (1 + .08 * h)[..., None]
    c = kar(c, hx('#d99400'), np.clip(n2, 0, .3) * .7 * (V > .5)); c = kar(c, hx('#fff0a0'), kabar * .45); c = kar(c, hx('#6a4600'), np.clip(golge * .6 + agz * .85, 0, 1))
    p, i, s_ = hx('#ffd83a'), hx('#fff4b8'), hx('#101010')
    def sr(a, t): q = saydam(a, t, 24, p, i, .74, .92, .13 * 1, .0, dip=hx('#ffc800')); z = yumusak(.34, .5, t) * (1 - yumusak(.86, .93, t)) * yumusak(.0, .04, a) * (1 - yumusak(.86, .99, a)); q[..., :3] = kar(q[..., :3], s_, z * .95); q[..., 3] = np.maximum(q[..., 3], z * .97 * kenar(a, t, 24, .13)); return q
    def an(a, t): q = saydam(a, t, 11, p, i, .66, .9, .05, dip=hx('#ffc800')); z = yumusak(.5, .66, t) * (1 - yumusak(.9, .97, t)) * .85; q[..., :3] = kar(q[..., :3], s_, z); return q
    def ka(a, t): q = saydam(a, t, 6, p, i, .7, .9); z = 1 - yumusak(.16, .4, a); q[..., :3] = kar(q[..., :3], s_, z * .93); q[..., 3] = np.maximum(q[..., 3], z * .95 * kenar(a, t, 6)); return q
    bitir(b, g, c, H_, np.clip(.36 - .1 * parl + .1 * kn, .16, 1), np.clip(.2 * parl + .08, 0, .4), goz_dokusu('#3a3428', '#7a6a3a', '#0c0a06', .52), ge, ci, yuzgec_doku({KUY: lambda a, t: saydam(a, t, 17, p, i, .55, .85, .04, dip=hx('#ffc800'), dip_boy=.25), SIR: sr, ANA: an, KAR: ka, GOG: lambda a, t: saydam(a, t, 12, hx('#ffe88a'), i, .12, .42)}))


def vatoz(ge, ci):
    b = Balik('vatoz', 7.6, [0, .04, .1, .2, .33, .48, .64, .8, .92, 1], [.034, .062, .096, .134, .146, .132, .102, .076, .066, .068], [.022, .03, .038, .044, .046, .048, .05, .048, .05, .054], [.086, .122, .152, .172, .164, .134, .094, .06, .04, .028], [-.014, -.01, -.006, 0, 0, 0, 0, .002, .004, .004], p=1.0, q=.62, burun=.1)
    b.govde_ag(66, 30); b.goz(.185, .8, .16, .5)
    kuyruk(b, 29, 27, [1.75, 1.9, 1.9, 1.85, 1.95, 2.1, 2.25], 14, dalga=.02, sik=1)
    b.yuzgec(sirt_taban(b, .33, .5, 21), yonler(21, 70, 24, [2.3, 2.6, 2.4, 1.9, 1.35]), SIR, 14, kivrim=(.08, .06, 0), dalga=.025, sik=1.2); b.yuzgec(sirt_taban(b, .77, .83, 7), yonler(7, 46, 10, [.5, .6, .35]), YAG, 6); b.yuzgec(sirt_taban(b, .68, .74, 7, 0), yonler(7, -44, -14, [.5, .6, .4]), ANA, 6)
    cift(b, .23, .3, 13, .5, -14, 14, [1.7, 2.0, 1.4], GOG, .92, 11); cift(b, .47, .26, 11, .34, -12, 12, [1.0, 1.25, .8], KAR, .8, 9)
    r = np.random.default_rng(5)                                                                # burun cevresinde etli bogumlar (erkek Ancistrus)
    for yan in (1, -1):
        for u, v, by in ((.012, .62, .75), (.02, .5, .85), (.045, .56, .95), (.075, .54, .9), (.11, .52, .7), (.03, .76, .7), (.07, .74, .62)): q = b.nokta(u, v, yan); b.biyik(q - [.02, .01, 0], (.95 - u * 5, .05 + r.random() * .3, yan * (.35 + u * 6)), by * .46, .075, (-.05, .04 + r.random() * .12, yan * .25))
    U, V, S, Y, g, h, kn, golge, kabar, agz, bas, _ = ortak(b, b.L / 24, .27, ag_v=.2); n = alacali(U, V, (9, 6), 5); n2 = alacali(U, V, (40, 26), 7); zir = yumusak(.29, .35, U)
    ks = S / (b.L * .034); sira = np.floor((V - .3) * 8); fr = np.mod(ks + .5 * np.mod(sira, 2), 1); yn = np.mod((V - .3) * 8, 1); plaka = np.clip(fr * .9, 0, 1) * zir; dik = np.maximum(np.exp(-(np.minimum(fr, 1 - fr) / .09) ** 2), np.exp(-(np.minimum(yn, 1 - yn) / .08) ** 2) * .8) * zir * (V > .3); omur = np.exp(-((yn - .5) / .1) ** 2) * zir * (V > .3)
    H_ = b.L * (.005 * plaka - .0045 * dik + .0022 * omur) + n2 * b.L * .0011
    c = kar(duz(U, '#4a3b28'), hx('#2a2118'), np.clip(.5 + n * 1.5, 0, 1)); c = kar(c, hx('#8a7550'), np.clip(n2 * 1.3, 0, .4)); kus = np.exp(-(np.abs(np.mod(U * 5.2 + .1, 1) - .5) / .17) ** 2) * yumusak(.3, .42, U) * yumusak(.42, .6, V); c = kar(c, hx('#1a1510'), kus * .5)
    bn = benek(S + 40, Y + 40, b.L * .034, .1, .26, 7); c = kar(c, hx('#e2d3a0'), bn * .72 * yumusak(.3, .44, V)); c = kar(c, hx('#d8c8a4'), (1 - yumusak(.2, .36, V)) * .88); c = c * (1 - .42 * dik)[..., None] * (1 + .22 * plaka)[..., None]; c = kar(c, hx('#120e0a'), np.clip(golge * .5, 0, 1))
    def f(N, adim=1.15):
        def w(a, t):
            q = saydam(a, t, N, hx('#3a2c1a'), hx('#6e5836'), .9, .98, .05, .02, dip=hx('#33291d')); z = np.exp(-((np.mod(t * 9 + .5 * np.mod(np.floor(a * N), 2), 1) - .5) / .17) ** 2) * np.exp(-((np.mod(a * N, 1) - .5) / .22) ** 2) * yumusak(.08, .2, t); q[..., :3] = kar(q[..., :3], hx('#dccb98'), z * .8); q[..., :3] = kar(q[..., :3], hx('#d8c48c'), yumusak(.93, .98, t) * .5); return q
        return w
    bitir(b, g, c, H_, np.clip(.6 - .1 * plaka + .1 * dik, .3, 1), np.zeros(U.shape), goz_dokusu('#8a6a34', '#c69a48', '#15100a', .4), ge, ci, yuzgec_doku({KUY: f(15), SIR: f(9), ANA: f(5), KAR: f(6), GOG: f(8), YAG: f(4)}), '#4e3f2a')


TUR = dict(neon=neon, lepistes=lepistes, koridoras=koridoras, beta=betta, japon=japon, melek=melek, kilic=kilic, prenses=prenses, vatoz=vatoz)
if __name__ == '__main__':
    ad, ci, ge = sys.argv[sys.argv.index('--') + 1:][:3]
    for a in (TUR if ad == 'hepsi' else ad.split(',')): TUR[a](ge, ci)
