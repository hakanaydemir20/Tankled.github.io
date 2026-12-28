"""Uzaklik alanindan hafif web modeli (.glb): yuksek detay -> sade ag + pisirilmis renk/golge/normal dokusu."""
import json, os, struct, time
import bpy, numpy as np, openvdb
F = np.float32


def ag_cikar(alan, kutu, adim):
    """Once kaba, sonra yalniz yuzeye yakin noktalari ince hesaplar."""
    alt, ust = np.array(kutu[0], F), np.array(kutu[1], F); K = 4
    n = np.ceil((ust - alt) / (adim * K)).astype(int)
    kx, ky, kz = np.meshgrid(*[np.arange(m) for m in n], indexing='ij')
    P = alt + (np.stack([kx, ky, kz], -1).reshape(-1, 3).astype(F) * K + (K - 1) / 2) * F(adim)
    kaba = np.concatenate([alan(P[i:i + 400000], False)[0] for i in range(0, len(P), 400000)]).reshape(n)
    etkin = np.abs(kaba) < adim * K * 1.5 + .55
    buyuk = np.where(kaba < 0, F(-1), F(1)).repeat(K, 0).repeat(K, 1).repeat(K, 2)
    ix = np.argwhere(etkin.repeat(K, 0).repeat(K, 1).repeat(K, 2))
    d = np.empty(len(ix), F)
    for i in range(0, len(ix), 400000):
        d[i:i + 400000] = alan(alt + ix[i:i + 400000].astype(F) * F(adim), True)[0]
    buyuk[ix[:, 0], ix[:, 1], ix[:, 2]] = np.clip(d, -1, 1)
    g = openvdb.FloatGrid(1.0); g.copyFromArray(buyuk)
    nk, dortgen = g.convertToQuads(0.0)
    return alt + nk.astype(F) * F(adim), dortgen.astype(np.int32)


def nesne(ad, nk, yuz):
    m = bpy.data.meshes.new(ad); k = yuz.shape[1]
    m.vertices.add(len(nk)); m.vertices.foreach_set('co', nk.ravel())
    m.loops.add(yuz.size); m.loops.foreach_set('vertex_index', yuz.ravel())
    m.polygons.add(len(yuz)); m.polygons.foreach_set('loop_start', np.arange(0, yuz.size, k, dtype=np.int32))
    m.update(calc_edges=True); m.validate()
    m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool))
    o = bpy.data.objects.new(ad, m); bpy.context.collection.objects.link(o); return o


def en_buyuk_parca(nk, yuz, esik=.02):
    """Havada kalan kirintilari atar."""
    ana = np.arange(len(nk))
    for _ in range(200):
        en = ana[yuz].min(1); yeni = ana.copy()
        for j in range(yuz.shape[1]): np.minimum.at(yeni, yuz[:, j], en)
        yeni = yeni[yeni]
        if (yeni == ana).all(): break
        ana = yeni
    kok, sayi = np.unique(ana, return_counts=True); iyi = kok[sayi > sayi.max() * esik]
    t = np.isin(ana, iyi); es = np.cumsum(t) - 1
    return nk[t], es[yuz[t[yuz[:, 0]]]].astype(np.int32)


def secili(aktif, *diger):
    bpy.ops.object.select_all(action='DESELECT')
    for o in (*diger, aktif): o.select_set(True)
    bpy.context.view_layer.objects.active = aktif


def pisir(tur, dusuk, yuksek, boyut, tasma):
    img = bpy.data.images.new('p' + tur, boyut, boyut, float_buffer=True); img.colorspace_settings.name = 'Non-Color'
    n = dusuk.data.materials[0].node_tree.nodes; t = n.new('ShaderNodeTexImage'); t.image = img; n.active = t
    secili(dusuk, yuksek)
    bpy.ops.object.bake(type=tur, use_selected_to_active=True, cage_extrusion=tasma, max_ray_distance=tasma * 2.2, margin=6, use_clear=True)
    a = np.empty(boyut * boyut * 4, F); img.pixels.foreach_get(a); n.remove(t); bpy.data.images.remove(img)
    return a.reshape(boyut, boyut, 4)[..., :3]


def doldur(bozuk, *resimler, tur=40):
    r = [a.copy() for a in resimler]; b = bozuk.copy()
    for _ in range(tur):
        if not b.any(): break
        iyi = ~b; say = np.zeros(b.shape, F); top = [np.zeros_like(a) for a in r]
        for e, k in ((0, 1), (0, -1), (1, 1), (1, -1)):
            g = np.roll(iyi, k, e); say += g
            for t, a in zip(top, r): t += np.roll(a * iyi[..., None], k, e)
        y = b & (say > 0)
        for t, a in zip(top, r): a[y] = t[y] / say[y][:, None]
        b &= ~y
    return r


def srgb(x):
    x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)


def dogrusal(hexler):
    a = np.array([[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)] for h in hexler]); return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).astype(F)


def webp(a, yol, kalite):
    h, w = a.shape[:2]; img = bpy.data.images.new('w', w, h, alpha=False); img.colorspace_settings.name = 'Non-Color'
    b = np.ones((h, w, 4), F); b[..., :3] = a; img.pixels.foreach_set(b.ravel()); img.file_format = 'WEBP'; img.filepath_raw = yol
    img.save(filepath=yol, quality=kalite); bpy.data.images.remove(img); return open(yol, 'rb').read()


def glb_yaz(yol, parcalar, puruz):
    """parcalar: [(ad, nk, normal, uv, ucgen, renk_webp, normal_webp)]; konum int16, normal int8 (KHR_mesh_quantization)."""
    ikili = bytearray(); bv, ac, dugum, mesh, img, tex, mal = [], [], [], [], [], [], []
    def ekle(b, hedef=None, adim=None):
        while len(ikili) % 4: ikili.append(0)
        d = {'buffer': 0, 'byteOffset': len(ikili), 'byteLength': len(b)}
        if hedef: d['target'] = hedef
        if adim: d['byteStride'] = adim
        ikili.extend(b); bv.append(d); return len(bv) - 1
    for ad, nk, nr, uv, uc, rw, nw in parcalar:
        orta = (nk.min(0) + nk.max(0)) / 2; ol = float((nk.max(0) - nk.min(0)).max() / 2)
        q = np.zeros((len(nk), 4), np.int16); q[:, :3] = np.round((nk - orta) / ol * 32767)
        nq = np.zeros((len(nk), 4), np.int8); nq[:, :3] = np.round(nr * 127)
        ac += [{'bufferView': ekle(q.tobytes(), 34962, 8), 'componentType': 5122, 'normalized': True, 'count': len(nk), 'type': 'VEC3',
                'min': q[:, :3].min(0).tolist(), 'max': q[:, :3].max(0).tolist()},
               {'bufferView': ekle(nq.tobytes(), 34962, 4), 'componentType': 5120, 'normalized': True, 'count': len(nk), 'type': 'VEC3'},
               {'bufferView': ekle(np.round(np.clip(uv, 0, 1) * 65535).astype(np.uint16).tobytes(), 34962, 4), 'componentType': 5123, 'normalized': True, 'count': len(nk), 'type': 'VEC2'},
               {'bufferView': ekle(uc.astype(np.uint16 if len(nk) < 65535 else np.uint32).tobytes(), 34963), 'componentType': 5123 if len(nk) < 65535 else 5125, 'count': int(uc.size), 'type': 'SCALAR'}]
        a = len(ac) - 4
        if rw is not None:
            for b in (rw, nw):
                img.append({'bufferView': ekle(b), 'mimeType': 'image/webp'}); tex.append({'sampler': 0, 'extensions': {'EXT_texture_webp': {'source': len(img) - 1}}})
            mal.append({'pbrMetallicRoughness': {'baseColorTexture': {'index': len(tex) - 2}, 'metallicFactor': 0, 'roughnessFactor': puruz}, 'normalTexture': {'index': len(tex) - 1}})
        mesh.append({'primitives': [{'attributes': {'POSITION': a, 'NORMAL': a + 1, 'TEXCOORD_0': a + 2}, 'indices': a + 3, 'material': len(mal) - 1}]})
        dugum.append({'name': ad, 'mesh': len(mesh) - 1, 'translation': orta.tolist(), 'scale': [ol] * 3})
    while len(ikili) % 4: ikili.append(0)
    j = {'asset': {'version': '2.0', 'generator': 'Tankled dekor'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(dugum)))}], 'nodes': dugum, 'meshes': mesh, 'accessors': ac,
         'bufferViews': bv, 'images': img, 'textures': tex, 'samplers': [{'magFilter': 9729, 'minFilter': 9987}], 'materials': mal, 'buffers': [{'byteLength': len(ikili)}],
         'extensionsUsed': ['KHR_mesh_quantization', 'EXT_texture_webp'], 'extensionsRequired': ['KHR_mesh_quantization', 'EXT_texture_webp']}
    b = json.dumps(j, separators=(',', ':')).encode(); b += b' ' * (-len(b) % 4)
    with open(yol, 'wb') as f:
        f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(b) + len(ikili))); f.write(struct.pack('<I4s', len(b), b'JSON') + b); f.write(struct.pack('<I4s', len(ikili), b'BIN\0') + ikili)


def malzeme(ad, kur):
    m = bpy.data.materials.new(ad); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    o = n.new('ShaderNodeOutputMaterial'); kur(n, l, o); return m


def uret(ad, parcalar, cikti, gecici, ucgen=9000, doku=1024, adim=.1, puruz=.85, ao_mesafe=2.5, ao_guc=1.0, onizle=True):
    """parcalar: [(ad, alan, kutu, renk_fonk)]; renk_fonk(p, normal, g) -> dogrusal RGB. Hepsi tek dokuyu paylasir."""
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.samples = 24; s.cycles.use_denoising = False
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = True
    s.cycles.device = 'GPU'; w = bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = ao_mesafe
    yuk, dus, sinir, kay = [], [], [], 0.0
    for pad, alan, kutu, renk in parcalar:
        nk, yz = ag_cikar(alan, kutu, adim); nk, yz = en_buyuk_parca(nk, yz)
        h = nesne(pad + '_y', nk, yz); nr = np.empty(len(h.data.vertices) * 3, F); h.data.vertices.foreach_get('normal', nr); nr = nr.reshape(-1, 3)
        g = np.concatenate([alan(nk[i:i + 400000], True)[1] for i in range(0, len(nk), 400000)])
        c = np.ones((len(nk), 4), F); c[:, :3] = np.clip(renk(nk, nr, g), 0, 1)
        at = h.data.color_attributes.new('Renk', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', c.ravel())
        l = h.copy(); l.data = h.data.copy(); l.name = pad; bpy.context.collection.objects.link(l)
        pay = ucgen * len(yz) / 1.0
        for o in (h, l): o.location.x = kay            # parcalar pisirmede birbirini gormesin
        kay += (kutu[1][0] - kutu[0][0]) + 30; yuk.append(h); dus.append(l); sinir.append(len(yz))
    top = sum(sinir)
    for l, nq in zip(dus, sinir):
        y = l.modifiers.new('y', 'SMOOTH'); y.factor = .5; y.iterations = 3        # ince oluklar normal haritasinda kalsin
        d = l.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, ucgen * (nq / top) / (nq * 2)); d.use_collapse_triangulate = True
        secili(l); bpy.ops.object.modifier_apply(modifier='y'); bpy.ops.object.modifier_apply(modifier='d')
    def yay(n, l, o):
        a = n.new('ShaderNodeVertexColor'); a.layer_name = 'Renk'; e = n.new('ShaderNodeEmission'); l.new(a.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0])
    ym = malzeme('y', yay); dm = malzeme('d', lambda n, l, o: l.new(n.new('ShaderNodeBsdfDiffuse').outputs[0], o.inputs[0]))
    for h in yuk: h.data.materials.clear(); h.data.materials.append(ym)
    for l in dus: l.data.materials.clear(); l.data.materials.append(dm)
    asil = []                                                                        # UV, yumusatilmis kopyada acilir: buyuk parcalar
    for l in dus:
        c = np.empty(len(l.data.vertices) * 3, F); l.data.vertices.foreach_get('co', c); asil.append(c)
        y = l.modifiers.new('y', 'SMOOTH'); y.factor = .5; y.iterations = 14; secili(l); bpy.ops.object.modifier_apply(modifier='y')
    secili(dus[0], *dus[1:]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.25, island_margin=.003, area_weight=0, correct_aspect=True)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.004)
    bpy.ops.object.mode_set(mode='OBJECT')
    for l, c in zip(dus, asil): l.data.vertices.foreach_set('co', c); l.data.update()
    adlar = [l.name for l in dus]; konum = [l.location.x for l in dus]
    if len(dus) > 1:   # tek dokuya pisirmek icin gecici olarak birlestir
        for i, l in enumerate(dus):
            a = l.data.attributes.new('parca', 'INT', 'FACE'); a.data.foreach_set('value', np.full(len(l.data.polygons), i, np.int32))
        secili(dus[0], *dus[1:]); bpy.ops.object.join(); secili(yuk[0], *yuk[1:]); bpy.ops.object.join()
    L, H = dus[0], yuk[0]; tas = max(.25, adim * 3)
    nrm = pisir('NORMAL', L, H, doku, tas); col = pisir('EMIT', L, H, doku, tas); ao = pisir('AO', L, H, doku, tas)[..., :1]
    bozuk = (nrm[..., 2] < .58) | (ao[..., 0] < .012)                                   # isinin iskaladigi noktalar: komsudan doldur
    col, nrm, ao = doldur(bozuk, col, nrm, ao)
    ao = np.clip(ao * 1.05, 0, 1) ** ao_guc
    renkli = srgb(col * (.18 + .82 * ao))
    rw = webp(renkli, f'{gecici}/{ad}-renk.webp', 76); nw = webp(nrm, f'{gecici}/{ad}-normal.webp', 72)
    m = L.data; m.calc_loop_triangles(); n = len(m.loops)
    vi = np.empty(n, np.int32); m.loops.foreach_get('vertex_index', vi); uv = np.empty(n * 2, F); m.uv_layers[0].uv.foreach_get('vector', uv); uv = uv.reshape(-1, 2)
    co = np.empty(len(m.vertices) * 3, F); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vn = np.empty_like(co).ravel(); m.vertices.foreach_get('normal', vn); vn = vn.reshape(-1, 3)
    tr = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', tr); tr = tr.reshape(-1, 3)
    tp = np.empty(len(tr), np.int32); m.loop_triangles.foreach_get('polygon_index', tp)
    fp = np.zeros(len(m.polygons), np.int32)
    if 'parca' in m.attributes: m.attributes['parca'].data.foreach_get('value', fp)
    cik = []
    for i, a in enumerate(adlar):
        t = tr[fp[tp] == i]; an = np.column_stack([vi[t.ravel()].astype(np.int64), np.round(uv[t.ravel()] * 65535).astype(np.int64)])
        tek, ilk, ters = np.unique(an, axis=0, return_index=True, return_inverse=True); lp = t.ravel()[ilk]
        kk = co[vi[lp]] - np.array([konum[i] - konum[0], 0, 0], F); uu = uv[lp].copy(); uu[:, 1] = 1 - uu[:, 1]
        cik.append((a, kk, vn[vi[lp]], uu, ters.reshape(-1, 3), rw if i == 0 else None, nw))
    glb_yaz(cikti, cik, puruz)
    print(f'TK {ad}: {sum(len(c[4]) for c in cik)} ucgen, {os.path.getsize(cikti) // 1024} KB, {time.time() - t0:.0f} sn', flush=True)
    if onizle: onizleme(ad, L, H, f'{gecici}/{ad}-renk.webp', f'{gecici}/{ad}-normal.webp', puruz, gecici)


def onizleme(ad, L, H, renk, normal, puruz, gecici):
    from mathutils import Vector
    s = bpy.context.scene; H.hide_render = True
    def k(n, l, o):
        b = n.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = puruz; l.new(b.outputs[0], o.inputs[0])
        t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(renk); l.new(t.outputs[0], b.inputs['Base Color'])
        t2 = n.new('ShaderNodeTexImage'); t2.image = bpy.data.images.load(normal); t2.image.colorspace_settings.name = 'Non-Color'
        nm = n.new('ShaderNodeNormalMap'); l.new(t2.outputs[0], nm.inputs['Color']); l.new(nm.outputs[0], b.inputs['Normal'])
    L.data.materials.clear(); L.data.materials.append(malzeme('o', k))
    kose = [L.matrix_world @ Vector(c) for c in L.bound_box]; mn = Vector([min(c[i] for c in kose) for i in range(3)]); mx = Vector([max(c[i] for c in kose) for i in range(3)])
    ort = (mn + mx) / 2; ol = max(mx - mn)
    bpy.ops.mesh.primitive_plane_add(size=ol * 30, location=(ort.x, mn.y + .05, ort.z), rotation=(-np.pi / 2, 0, 0))
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); bpy.context.collection.objects.link(cam); s.camera = cam; cam.data.lens = 60
    cam.location = ort + Vector((.35, .3, 1)).normalized() * max(ol, (mx.y - mn.y) * 1.4) * 2.1
    z = (cam.location - ort).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); y = z.cross(x)
    from mathutils import Matrix
    cam.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
    for d, e, r in (((-.6, 1, .7), 3.2, .15), ((1, .5, .2), .8, .5)):
        g = bpy.data.objects.new('g', bpy.data.lights.new('g', 'SUN')); g.data.energy = e; g.data.angle = r; bpy.context.collection.objects.link(g)
        g.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler()
    s.world.use_nodes = True; bg = s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.8, .85, .9, 1); bg.inputs[1].default_value = .6
    s.render.resolution_x, s.render.resolution_y = 720, 540; s.cycles.samples = 40; s.cycles.use_denoising = True; s.view_settings.view_transform = 'Standard'
    s.render.image_settings.file_format = 'JPEG'; s.render.filepath = f'{gecici}/{ad}-onizleme.jpg'; bpy.ops.render.render(write_still=True)
