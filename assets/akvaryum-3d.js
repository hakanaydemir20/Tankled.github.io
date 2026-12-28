// Tankled 3D akvaryum sahnesi — gerçekçi render.
// Birim: 1 = 1 cm. x = uzunluk, y = yükseklik, z = derinlik (ön yüz +z).
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RectAreaLightUniformsLib } from 'three/addons/lights/RectAreaLightUniformsLib.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { SimplexNoise } from 'three/addons/math/SimplexNoise.js';
import { mergeGeometries, mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';

/* ---------- Yardımcılar ---------- */

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const lerp = (a, b, t) => a + (b - a) * t;
const between = (r, [a, b]) => lerp(a, b, r());
const hashStr = s => [...String(s)].reduce((h, c) => (Math.imul(h, 31) + c.charCodeAt(0)) >>> 0, 7);
const clamp = THREE.MathUtils.clamp;

function disposeTree(obj) {
  obj.traverse(o => {
    if (o.geometry && !o.geometry.userData.shared) o.geometry.dispose();
    if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { if (!m.userData.shared) m.dispose(); });
  });
}

function canvasTexture(w, h, draw, { repeat = true, srgb = true } = {}) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

// Gri tonlu bir yükseklik tuvalinden normal haritası üretir (dikişsiz)
function normalFromCanvas(src, strength = 2) {
  const w = src.width, h = src.height;
  const d = src.getContext('2d').getImageData(0, 0, w, h).data;
  const H = (x, y) => d[(((y + h) % h) * w + ((x + w) % w)) * 4] / 255;
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const ctx = c.getContext('2d'), out = ctx.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const dx = (H(x - 1, y) - H(x + 1, y)) * strength, dy = (H(x, y - 1) - H(x, y + 1)) * strength;
    const len = Math.hypot(dx, dy, 1), i = (y * w + x) * 4;
    out.data[i] = (dx / len * 0.5 + 0.5) * 255;
    out.data[i + 1] = (dy / len * 0.5 + 0.5) * 255;
    out.data[i + 2] = (1 / len * 0.5 + 0.5) * 255;
    out.data[i + 3] = 255;
  }
  ctx.putImageData(out, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}

/* ---------- Su altı shader eklentileri ---------- */

// Tüm su altı malzemeleri bu ortak değerleri kullanır
const U = {
  uTime: { value: 0 },
  uWaterTop: { value: 30 },
  uYari: { value: new THREE.Vector2(1e4, 1e4) }, // camın iç yarı ölçüsü (x, z): yapraklar bunun dışına taşmaz
  uFloor: { value: 0 },
  uCaustic: { value: 0.32 },
  uLightView: { value: new THREE.Vector3(0, 1, 0) },
  uSway: { value: 0.0009 },
};

const CAUSTIC_GLSL = `
float tkCaustic(vec2 p, float t) {
  vec2 i = p; float c = 1.0; float inten = 0.005;
  for (int n = 0; n < 4; n++) {
    float tt = t * (1.0 - (3.5 / float(n + 1)));
    i = p + vec2(cos(tt - i.x) + sin(tt + i.y), sin(tt - i.y) + cos(tt + i.x));
    float sx = sin(i.x + tt), cy = cos(i.y + tt);
    sx = sign(sx) * max(abs(sx), 1e-3); cy = sign(cy) * max(abs(cy), 1e-3);
    c += 1.0 / max(length(vec2(p.x / (sx / inten), p.y / (cy / inten))), 1e-3);
  }
  c /= 4.0;
  c = 1.17 - pow(max(c, 0.0), 1.4);
  return clamp(pow(abs(c), 8.0), 0.0, 1.0);
}`;

// opts: { caustics, sway: true (boya göre) | 'yaprak' (yalnız yaprak ucu), translucent, gradient: [c0, c1] }
function underwater(mat, opts = {}) {
  const { caustics = true, sway = false, translucent = false, gradient = null } = opts;
  const c0 = gradient ? new THREE.Color(gradient[0]) : null, c1 = gradient ? new THREE.Color(gradient[1]) : null;
  mat.customProgramCacheKey = () => `tk-${caustics}-${sway}-${translucent}-${!!gradient}`;
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    if (gradient) { sh.uniforms.c0 = { value: c0 }; sh.uniforms.c1 = { value: c1 }; }
    const defs = `${caustics ? '#define TK_CAUSTICS\n' : ''}${sway ? '#define TK_SWAY\n' : ''}${sway === 'yaprak' ? '#define TK_SWAY_YAPRAK\n' : ''}${translucent ? '#define TK_TRANSLUCENT\n' : ''}${gradient ? '#define TK_GRADIENT\n' : ''}`;
    sh.vertexShader = defs + sh.vertexShader
      .replace('#include <common>', `#include <common>
uniform float uTime; uniform float uFloor; uniform float uSway; uniform vec2 uYari;
varying vec3 vWPos;
#ifdef TK_GRADIENT
attribute vec3 t; varying float vT;
#endif`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
#ifdef TK_GRADIENT
vT = t.x;
#endif`)
      .replace('#include <project_vertex>', `
vec4 tkW = vec4(transformed, 1.0);
#ifdef USE_INSTANCING
tkW = instanceMatrix * tkW;
#endif
tkW = modelMatrix * tkW;
#ifdef TK_SWAY
float tkH = max(0.0, tkW.y - uFloor);
#ifdef TK_SWAY_YAPRAK
float tkS = t.x * t.x * uSway * 160.0;
#else
float tkS = tkH * tkH * uSway;
#endif
tkW.x += sin(uTime * 1.1 + tkW.x * 0.12 + tkW.z * 0.07) * tkS;
tkW.z += cos(uTime * 0.9 + tkW.z * 0.15 + tkW.x * 0.05) * tkS * 0.7;
vec2 tkQ = max(abs(tkW.xz) - (uYari - 2.0), 0.0); // son 2 cm'de yumuşakça cama yaslanır
tkW.xz -= sign(tkW.xz) * (tkQ - 1.8 * (1.0 - exp(-tkQ / 1.8)));
#endif
vWPos = tkW.xyz;
vec4 mvPosition = viewMatrix * tkW;
gl_Position = projectionMatrix * mvPosition;`);
    sh.fragmentShader = defs + sh.fragmentShader
      .replace('#include <common>', `#include <common>
uniform float uTime; uniform float uWaterTop; uniform float uCaustic; uniform vec3 uLightView;
varying vec3 vWPos;
#ifdef TK_GRADIENT
uniform vec3 c0; uniform vec3 c1; varying float vT;
#endif
${CAUSTIC_GLSL}`)
      .replace('vec4 diffuseColor = vec4( diffuse, opacity );', `vec4 diffuseColor = vec4( diffuse, opacity );
#ifdef TK_GRADIENT
diffuseColor.rgb *= mix(c0, c1, smoothstep(0.1, 1.0, vT));
#endif`)
      .replace('#include <opaque_fragment>', `
#ifdef TK_CAUSTICS
if (vWPos.y < uWaterTop) {
  float tkC = tkCaustic(vWPos.xz * 0.13 + vec2(3.0), uTime * 0.45);
  float tkUp = clamp(dot(normal, uLightView), 0.0, 1.0);
  outgoingLight += diffuseColor.rgb * tkC * uCaustic * (0.25 + 0.75 * tkUp);
  float tkD = clamp((uWaterTop - vWPos.y) / 70.0, 0.0, 1.0);
  outgoingLight *= mix(vec3(1.0), vec3(0.82, 0.95, 0.96), tkD);
}
#endif
#ifdef TK_TRANSLUCENT
float tkB = clamp(-dot(normal, uLightView), 0.0, 1.0);
outgoingLight += diffuseColor.rgb * tkB * 0.5;
#endif
#include <opaque_fragment>`);
  };
  return mat;
}

/* ---------- Zemin görünümleri ---------- */

// mm: gerçek tane boyutu (mm), tas: üstüne serpilen taşlar [min, max] cm
const TILE_CM = 20; // doku karosunun kapladığı alan (cm); büyük tutulur ki tekrar fark edilmesin
const ZEMIN_GORUNUM = {
  aquasoil:     { base: '#2b2420', palette: ['#3a302a', '#1f1a17', '#4a3d33', '#2e2622', '#56463a'], mm: 2.6 },
  katmanli:     { base: '#c9b28a', palette: ['#d8c39c', '#b89d72', '#e3d4b3', '#a88d64', '#8d7a5c'], mm: 0.9, alt: 'aquasoil' },
  kil:          { base: '#7a3f2a', palette: ['#8c4a31', '#6b3322', '#9a5a3c', '#5e2e1f', '#a8653f'], mm: 3 },
  'dere-kumu':  { base: '#c9b28a', palette: ['#d8c39c', '#b89d72', '#e3d4b3', '#a88d64', '#8d7a5c'], mm: 0.9 },
  silis:        { base: '#e9e4d8', palette: ['#f4f1ea', '#dcd6c8', '#ffffff', '#cfc8b8', '#e2dccd'], mm: 0.7 },
  bazalt:       { base: '#262626', palette: ['#1b1b1b', '#333333', '#2a2a2a', '#444444', '#3a3a3a'], mm: 0.8 },
  'renkli-kum': { base: '#d9c8a8', palette: ['#e05a5a', '#4f86d9', '#f2c14e', '#5bbf6a', '#b86bd6', '#f28ec0', '#ffffff'], mm: 1.3 },
  mercan:       { base: '#efe9df', palette: ['#f7f3ec', '#e8dfd0', '#ffffff', '#e3d5c2', '#f0c9b5'], mm: 1.6 },
  cakil:        { base: '#8f887c', palette: ['#a39b8e', '#7c756a', '#b8b0a2', '#6b655c', '#9c8a74'], mm: 3.5, tas: [0.7, 1.5],
                  tasRenk: ['#a39b8e', '#7c756a', '#b8b0a2', '#6b655c', '#9c8a74', '#c2b7a3'] },
  lav:          { base: '#4a2620', palette: ['#5e2e24', '#3b2420', '#6f3a2c', '#2a1a17', '#7a4030'], mm: 4, tas: [0.8, 1.9],
                  tasRenk: ['#6b3326', '#3b2420', '#7a3b2c', '#4f2a22', '#2e1d19'] },
  ponza:        { base: '#d3ccbd', palette: ['#dcd6c9', '#c8c0af', '#e6e1d6', '#bdb4a2', '#d9d2c2'], mm: 3.5, tas: [0.6, 1.4],
                  tasRenk: ['#dcd6c9', '#c8c0af', '#e6e1d6', '#bdb4a2', '#cfc6b3'] },
  yok:          null,
};

const grainCache = new Map();
// Zemin dokusu: renk haritası + aynı tanelerden üretilen yumuşak normal haritası (dikişsiz, TILE_CM kaplar)
function grainTextures(key) {
  if (grainCache.has(key)) return grainCache.get(key);
  const g = ZEMIN_GORUNUM[key];
  const size = 1024, pxPerCm = size / TILE_CM;
  const color = document.createElement('canvas'), height = document.createElement('canvas');
  color.width = color.height = height.width = height.height = size;
  const cx = color.getContext('2d'), hx = height.getContext('2d');
  cx.fillStyle = g.base; cx.fillRect(0, 0, size, size);
  hx.fillStyle = '#404040'; hx.fillRect(0, 0, size, size);
  const r = rng(hashStr(key));
  const wrap = (x, y, rad, fn) => {
    for (const dx of [0, size, -size]) for (const dy of [0, size, -size]) {
      if (x + dx + rad < 0 || x + dx - rad > size || y + dy + rad < 0 || y + dy - rad > size) continue;
      fn(x + dx, y + dy);
    }
  };
  // Taneler: gerçek boyutuna göre
  const rad0 = Math.max(1.1, (g.mm / 10) * pxPerCm / 2);
  const n = Math.min(90000, Math.round((size * size) / (rad0 * rad0 * 2.6)));
  for (let i = 0; i < n; i++) {
    const x = r() * size, y = r() * size, rad = rad0 * (0.6 + r() * 0.8), ang = r() * Math.PI, sq = 0.7 + r() * 0.3;
    const col = g.palette[Math.floor(r() * g.palette.length)];
    wrap(x, y, rad, (px, py) => {
      cx.fillStyle = col;
      cx.beginPath(); cx.ellipse(px, py, rad, rad * sq, ang, 0, Math.PI * 2); cx.fill();
      hx.fillStyle = `rgb(${150 + (r() * 60) | 0},${150 + (r() * 60) | 0},${150 + (r() * 60) | 0})`;
      hx.beginPath(); hx.ellipse(px, py, rad * 0.9, rad * sq * 0.9, ang, 0, Math.PI * 2); hx.fill();
    });
  }
  // Ton lekeleri: ıslak/kuru, koyu/açık bölgeler (tekrarı gizler)
  for (let i = 0; i < 26; i++) {
    const x = r() * size, y = r() * size, rad = size * (0.08 + r() * 0.18), dark = r() > 0.5;
    wrap(x, y, rad, (px, py) => {
      const gr = cx.createRadialGradient(px, py, 0, px, py, rad);
      gr.addColorStop(0, dark ? 'rgba(20,15,10,.06)' : 'rgba(255,250,240,.05)');
      gr.addColorStop(1, 'rgba(0,0,0,0)');
      cx.fillStyle = gr; cx.fillRect(px - rad, py - rad, rad * 2, rad * 2);
    });
  }
  // Yükseklik haritasını yumuşat → normal haritası titreşmesin
  const soft = document.createElement('canvas');
  soft.width = soft.height = size;
  const sx = soft.getContext('2d');
  sx.filter = 'blur(1.2px)';
  sx.drawImage(height, 0, 0);
  const map = new THREE.CanvasTexture(color);
  map.wrapS = map.wrapT = THREE.RepeatWrapping;
  map.colorSpace = THREE.SRGBColorSpace;
  map.anisotropy = 8;
  const normal = normalFromCanvas(soft, 1.6);
  normal.anisotropy = 8;
  const res = { map, normal };
  grainCache.set(key, res);
  return res;
}

/* ---------- Hazır 3D modeller ---------- */

// Blender ile üretilen taş, kök, dekor ürünü ve balıklar (kaynak: _kaynak/blender/dekor).
// Yalnızca sahnede kullanılanlar indirilir. Taş/kök inene kadar (ya da inemezse) aşağıdaki kodla çizilen hali görünür.
const MODEL_KLASOR = new URL('modeller/sahne/', import.meta.url).href;
const modelYukleyici = new GLTFLoader();
const hazirModel = new Map(); // ad -> işlenmiş model | null (yüklenemedi)
const istekler = new Map();   // ad -> Promise
function modelYukle(ad) {
  if (!istekler.has(ad)) {
    istekler.set(ad, modelYukleyici.loadAsync(`${MODEL_KLASOR}${ad}.glb?v=1`)
      .then(ad.startsWith('balik-') ? balikModeliIsle : sabitModelIsle)
      .catch(e => { console.warn(`3D model yüklenemedi (${ad}):`, e); istekler.delete(ad); return null; })
      .then(m => { hazirModel.set(ad, m); return m; }));
  }
  return istekler.get(ad);
}

// Sıkıştırılmış (tamsayı) köşeleri santimetreye çevirir
function duzGeometri(mesh) {
  const g = new THREE.BufferGeometry();
  for (const [ad, a] of Object.entries(mesh.geometry.attributes)) {
    const d = new Float32Array(a.count * a.itemSize);
    for (let i = 0; i < a.count; i++) for (let k = 0; k < a.itemSize; k++) d[i * a.itemSize + k] = a.getComponent(i, k);
    g.setAttribute(ad === 'uv1' ? 'esnek' : ad, new THREE.BufferAttribute(d, a.itemSize));
  }
  g.setIndex(mesh.geometry.index);
  g.applyMatrix4(mesh.matrixWorld);
  g.computeBoundingBox();
  g.userData.shared = true;
  return g;
}

function sabitModelIsle(gltf) {
  const parcalar = [];
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => {
    if (!o.isMesh) return;
    const geo = duzGeometri(o), mat = underwater(o.material.clone(), { caustics: true });
    mat.userData.shared = true;
    mat.envMapIntensity = 0.9;
    parcalar.push({ geo, mat, ornek: yuzeyNoktalari(geo, 900, rng(11)), boy: geo.boundingBox.getSize(new THREE.Vector3()) });
  });
  return { parcalar };
}

// Yüzeyden alanla orantılı rastgele noktalar: yosun, epifit bitkiler ve balıkların engelden kaçması için
function yuzeyNoktalari(geo, adet, r) {
  const p = geo.attributes.position, ix = geo.index, n = ix.count / 3, birikim = new Float32Array(n);
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  const ucgen = i => { a.fromBufferAttribute(p, ix.getX(i * 3)); b.fromBufferAttribute(p, ix.getX(i * 3 + 1)); c.fromBufferAttribute(p, ix.getX(i * 3 + 2)); };
  let t = 0;
  for (let i = 0; i < n; i++) { ucgen(i); t += b.sub(a).cross(c.sub(a)).length(); birikim[i] = t; }
  const cikti = [];
  for (let k = 0; k < adet; k++) {
    const h = r() * t;
    let lo = 0, hi = n - 1;
    while (lo < hi) { const m = (lo + hi) >> 1; if (birikim[m] < h) lo = m + 1; else hi = m; }
    ucgen(lo);
    let u = r(), v = r();
    if (u + v > 1) { u = 1 - u; v = 1 - v; }
    const nokta = a.clone().addScaledVector(b.clone().sub(a), u).addScaledVector(c.clone().sub(a), v);
    cikti.push({ p: nokta, n: b.sub(a).cross(c.sub(a)).normalize().clone() });
  }
  return cikti;
}

// Birbirinden en uzak noktaları seçer (ilk nokta: en yüksek olan)
function uzakNoktalar(liste, adet) {
  if (!liste.length) return [];
  const sec = [liste.reduce((m, s) => (s.p.y > m.p.y ? s : m))], uz = liste.map(s => s.p.distanceToSquared(sec[0].p));
  while (sec.length < Math.min(adet, liste.length)) {
    let j = 0;
    uz.forEach((d, i) => { if (d > uz[j]) j = i; });
    sec.push(liste[j]);
    liste.forEach((s, i) => { uz[i] = Math.min(uz[i], s.p.distanceToSquared(liste[j].p)); });
  }
  return sec;
}

const modelAdi = def => `${def.tur === 'dekor' ? 'dekor' : def.tur}-${def.id.replace(/^dekor-/, '')}`;

/* ---------- Taş ve kökler ---------- */

// Akvaryumcularda satılan taş ve kök türleri. "not": suya etkisi (satıcı ve hobi bilgisine göre genel davranış)
export const HARDSCAPE = [
  { id: 'seiryu', tur: 'tas', ad: 'Seiryu taşı', renk: '#7b8388',
    aciklama: 'Mavi-gri, keskin hatlı ve beyaz damarlı. Iwagumi düzenlerinin klasiği.', not: 'Suyu hafifçe sertleştirir; pH ve KH biraz yükselir.' },
  { id: 'ejderha', tur: 'tas', ad: 'Ejderha taşı (Ohko)', renk: '#a8825a',
    aciklama: 'Kil renginde, bol gözenekli ve oyuklu doğal kaya.', not: 'Suyu etkilemez.' },
  { id: 'lav-tasi', tur: 'tas', ad: 'Lav taşı', renk: '#4a2a24',
    aciklama: 'Koyu kızıl-siyah, hafif ve gözenekli; yosun ve bitki tutturmak için ideal.', not: 'Suyu etkilemez.' },
  { id: 'nehir-tasi', tur: 'tas', ad: 'Dere / nehir taşı', renk: '#9c9486',
    aciklama: 'Suyla yuvarlanmış pürüzsüz doğal taşlar; bir adet 3–5 taşlık küme.', not: 'Genelde suyu etkilemez; kireçli olanlar sertleştirebilir.' },
  { id: 'kayrak', tur: 'tas', ad: 'Kayrak (arduvaz) taşı', renk: '#4c5156',
    aciklama: 'İnce katmanlı, yassı koyu gri taş; teras ve basamak düzenleri için.', not: 'Suyu etkilemez.' },
  { id: 'pagoda', tur: 'tas', ad: 'Pagoda taşı', renk: '#7d7466',
    aciklama: 'Yatay katmanlı, çizgili gri-kahve taş; dağ silueti düzenleri için.', not: 'Suyu etkilemez.' },
  { id: 'taslasmis-agac', tur: 'tas', ad: 'Taşlaşmış ağaç', renk: '#8a5a3a',
    aciklama: 'Ağaç dokusunu koruyan taşlaşmış odun; sıcak kahve-turuncu tonlar.', not: 'Genelde suyu etkilemez.' },
  { id: 'orumcek-koku', tur: 'odun', ad: 'Örümcek kökü (Spider wood)', renk: '#a8825c',
    aciklama: 'İnce, çok dallı açık kahve kök; ağaç ve orman düzenleri için.', not: 'İlk haftalarda yüzebilir, suyu hafif renklendirebilir; önceden suda bekletin.' },
  { id: 'red-moor', tur: 'odun', ad: 'Red moor kökü', renk: '#6a3a2a',
    aciklama: 'Kızıl-kahve, ince ve yoğun dallı kök; çalı ve ağaç görünümü verir.', not: 'Tanen salar; suyu çay rengine çevirebilir, pH biraz düşer.' },
  { id: 'malezya', tur: 'odun', ad: 'Malezya kütüğü', renk: '#4a3324',
    aciklama: 'Koyu kahve, ağır ve kalın gövdeli kütük; hemen batar.', not: 'Tanen salar; suyu çay rengine çevirebilir, pH biraz düşer.' },
  { id: 'mangrov', tur: 'odun', ad: 'Mangrov kökü', renk: '#3f2c20',
    aciklama: 'Kıvrımlı, çok köklü koyu kahve kök; doğal bataklık görünümü.', not: 'Tanen salar; önceden suda bekletin.' },
  { id: 'talawa', tur: 'odun', ad: 'Talawa kökü', renk: '#2f2520',
    aciklama: 'Çok koyu, sert, ağır ve kıvrımlı kök; uzun ömürlü.', not: 'Az tanen salar; hemen batar.' },
  { id: 'manzanita', tur: 'odun', ad: 'Manzanita dalı', renk: '#7a4533',
    aciklama: 'Kızıl kabuklu, pürüzsüz ve ağaç gibi dallanan dal.', not: 'İlk haftalarda yüzebilir; tanen salımı azdır.' },
  // Tankled dekorasyon ürünleri (akvaryum-dekorasyonu/ sayfasındaki kartlar). urun: karttaki bağlantı
  { id: 'dekor-kutuk', tur: 'dekor', ad: 'Orman Sığınağı', alt: 'Doğal görünümlü kütük', renk: '#8a4a2a', urun: 'dogal-gorunumlu-plastik-kutuk',
    aciklama: 'İçi oyuk, pencereli kütük; balıklara saklanma yeri olur.' },
  { id: 'dekor-kayalik', tur: 'dekor', ad: 'Gizli Mağara', alt: 'Doğal görünümlü kayalık', renk: '#4c5257', urun: 'dogal-gorunumlu-plastik-kayalik',
    aciklama: 'Katmanlı kayalardan oluşan, altından geçilebilen mağara.' },
  { id: 'dekor-kok', tur: 'dekor', ad: 'Orman Geçidi', alt: 'Doğal görünümlü kök', renk: '#7a5a3c', urun: 'dogal-gorunumlu-plastik-kok',
    aciklama: 'Kemer biçiminde kök; balıklar altından yüzerek geçer.' },
  { id: 'dekor-totem', tur: 'dekor', ad: 'Kadim Totem', alt: 'Doğal görünümlü kök totem', renk: '#b39468', urun: 'dogal-gorunumlu-kok-totem',
    aciklama: 'Yukarı doğru daralan, delikli kök kulesi.' },
  { id: 'dekor-agac', tur: 'dekor', ad: 'Bilge Ağaç', alt: 'Doğal görünümlü ağaç', renk: '#4c2814', urun: 'dogal-gorunumlu-plastik-agac',
    aciklama: 'Kalın gövdeli, dalları yukarı açılan yaşlı ağaç.' },
  { id: 'dekor-kayalar', tur: 'dekor', ad: 'Sisli Doruklar', alt: 'Doğal görünümlü kayalar', renk: '#5a656e', urun: 'dogal-gorunumlu-plastik-kayalar',
    aciklama: 'Farklı boyda sivri kayalardan dağ silueti.' },
];

const simplex = new SimplexNoise({ random: rng(4242) });
const fbm = (x, y, z, oct = 4) => {
  let s = 0, a = 0.5, f = 1;
  for (let i = 0; i < oct; i++) { s += a * simplex.noise3d(x * f, y * f, z * f); a *= 0.5; f *= 2.03; }
  return s;
};

// Taş görünüm ayarları: şekil (amp, freq, ridged, scale) ve renk fonksiyonu (p = birim küre noktası)
const TAS_STIL = {
  'seiryu': { amp: 0.34, freq: 1.5, ridged: true, scale: [1.05, 0.95, 0.85],
    color: (p, n, c) => { const v = Math.abs(simplex.noise3d(p.x * 3.2, p.y * 3.2 + 7, p.z * 3.2)); return v < 0.045 ? c.set('#d9dedc') : c.set('#6d767b').offsetHSL(0, 0, n * 0.12); } },
  'ejderha': { amp: 0.26, freq: 1.8, ridged: true, pits: true, scale: [1.2, 0.8, 1.0],
    color: (p, n, c) => simplex.noise3d(p.x * 6, p.y * 6, p.z * 6) > 0.5 ? c.set('#4a3524') : c.set('#a37d55').offsetHSL(0, 0, n * 0.15) },
  'lav-tasi': { amp: 0.2, freq: 2.6, ridged: false, pits: true, scale: [1.1, 0.8, 1.0],
    color: (p, n, c) => c.set(simplex.noise3d(p.x * 14, p.y * 14, p.z * 14) > 0.2 ? '#2d1c19' : '#6b3226').offsetHSL(0, 0, n * 0.08) },
  'nehir-tasi': { amp: 0.05, freq: 1.0, ridged: false, scale: [1.2, 0.6, 0.9], smooth: true,
    color: (p, n, c, hue) => c.set(hue).offsetHSL(0, 0, n * 0.1 + simplex.noise3d(p.x * 5, p.y * 5, p.z * 5) * 0.03) },
  'kayrak': { amp: 0.08, freq: 1.3, ridged: false, scale: [1.35, 0.22, 0.95],
    color: (p, n, c) => c.set('#4c5156').offsetHSL(0, 0, Math.sin(p.y * 40 + n * 4) * 0.03 + n * 0.05) },
  'pagoda': { amp: 0.2, freq: 1.4, ridged: true, scale: [1.0, 1.15, 0.8],
    color: (p, n, c) => c.set(Math.sin(p.y * 22 + n * 3) > 0.2 ? '#8a8072' : '#5a5247').offsetHSL(0, 0, n * 0.06) },
  'taslasmis-agac': { amp: 0.1, freq: 1.2, ridged: false, scale: [1.7, 0.6, 0.6],
    color: (p, n, c) => { const b = Math.sin(p.z * 18 + p.y * 10 + n * 5); return c.set(b > 0.5 ? '#b0723e' : b > -0.3 ? '#8a5a3a' : '#6e6258').offsetHSL(0, 0, n * 0.05); } },
};
const NEHIR_RENK = ['#9c9486', '#8a8378', '#b3a894', '#7b766f', '#a39580'];

const rockMats = new Map();
function rockMaterial() {
  if (!rockMats.has('rock')) {
    const m = underwater(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92, metalness: 0 }), { caustics: true });
    m.userData.shared = true;
    rockMats.set('rock', m);
  }
  return rockMats.get('rock');
}

// Tek bir taş: gürültüyle şekillenmiş küre, alt kısmı zemine gömülecek şekilde düzleştirilmiş
function buildRock(stil, size, r, hue) {
  const st = TAS_STIL[stil];
  let geo = new THREE.IcosahedronGeometry(1, st.smooth ? 4 : 5);
  geo.deleteAttribute('normal'); geo.deleteAttribute('uv');
  geo = mergeVertices(geo); // yüzeyler pürüzsüz gölgelensin (köşeli görünmesin)
  const pos = geo.attributes.position, colors = new Float32Array(pos.count * 3);
  const seed = r() * 100, p = new THREE.Vector3(), c = new THREE.Color();
  for (let i = 0; i < pos.count; i++) {
    p.fromBufferAttribute(pos, i).normalize();
    let n = fbm(p.x * st.freq + seed, p.y * st.freq, p.z * st.freq);
    if (st.ridged) n = 0.5 - Math.abs(n);
    let rad = 1 + n * st.amp * 2;
    if (st.pits && simplex.noise3d(p.x * 7 + seed, p.y * 7, p.z * 7) > 0.55) rad -= 0.06;
    let y = p.y * rad * st.scale[1];
    if (y < -0.3 * st.scale[1]) y = -0.3 * st.scale[1] + (y + 0.3 * st.scale[1]) * 0.1;
    pos.setXYZ(i, p.x * rad * st.scale[0], y, p.z * rad * st.scale[2]);
    st.color(p, n, c, hue);
    colors[i * 3] = c.r; colors[i * 3 + 1] = c.g; colors[i * 3 + 2] = c.b;
  }
  geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, rockMaterial());
  m.scale.setScalar(size);
  m.castShadow = m.receiveShadow = true;
  return m;
}

/* Kökler: sivrilen eğri borulardan dallar */
const barkTex = () => canvasTexture(64, 256, (x, w, h) => {
  x.fillStyle = '#b8b8b8'; x.fillRect(0, 0, w, h);
  const r = rng(77);
  for (let i = 0; i < 90; i++) {
    x.strokeStyle = r() > 0.5 ? 'rgba(255,255,255,.35)' : 'rgba(0,0,0,.35)';
    x.lineWidth = 0.5 + r() * 2;
    const px = r() * w;
    x.beginPath(); x.moveTo(px, 0);
    for (let y = 0; y <= h; y += 16) x.lineTo(px + Math.sin(y * 0.05 + i) * 3, y);
    x.stroke();
  }
});
let barkCache = null;

function taperedTube(curve, r0, r1, radial = 8, tubular = 24) {
  const geo = new THREE.TubeGeometry(curve, tubular, 1, radial, false);
  const pos = geo.attributes.position, p = new THREE.Vector3(), v = new THREE.Vector3();
  for (let i = 0; i <= tubular; i++) {
    const t = i / tubular, c = curve.getPointAt(t), rad = lerp(r0, r1, Math.pow(t, 0.8));
    for (let j = 0; j <= radial; j++) {
      const k = i * (radial + 1) + j;
      v.fromBufferAttribute(pos, k).sub(c).multiplyScalar(rad * (0.9 + 0.2 * Math.sin(j * 1.7 + i)));
      p.copy(c).add(v);
      pos.setXYZ(k, p.x, p.y, p.z);
    }
  }
  geo.computeVertexNormals();
  // uç kapağı yerine ucu sivri bırakıyoruz; tabandaki açıklık zemine gömülür
  return geo;
}

// Doğal bir dal eğrisi: yön boyunca rastgele sapmalarla
function branchCurve(r, start, dir, len, jitter) {
  const pts = [start.clone()];
  const d = dir.clone().normalize(), p = start.clone();
  for (let i = 1; i <= 4; i++) {
    d.add(new THREE.Vector3((r() - 0.5) * jitter, (r() - 0.5) * jitter * 0.6, (r() - 0.5) * jitter)).normalize();
    p.addScaledVector(d, len / 4);
    pts.push(p.clone());
  }
  return new THREE.CatmullRomCurve3(pts);
}

const ODUN_STIL = {
  'orumcek-koku': { kol: [7, 12], egim: [20, 70], boy: [0.55, 1.0], r0: 0.75, r1: 0.12, alt: 2, jitter: 0.9 },
  'red-moor': { kol: [10, 16], egim: [15, 75], boy: [0.45, 0.95], r0: 0.5, r1: 0.08, alt: 3, jitter: 1.0 },
  'malezya': { yatay: true, kol: [1, 1], boy: [0.55, 0.7], r0: 2.4, r1: 1.2, alt: 1, altKisa: true, jitter: 0.5 },
  'mangrov': { yatay: true, kol: [1, 1], boy: [0.6, 0.75], r0: 1.5, r1: 0.5, kok: [6, 9], alt: 1, jitter: 0.6 },
  'talawa': { kol: [2, 3], egim: [35, 65], boy: [0.6, 0.9], r0: 1.5, r1: 0.35, alt: 1, jitter: 1.3 },
  'manzanita': { agac: true, kol: [1, 1], boy: [0.4, 0.45], r0: 1.1, r1: 0.6, alt: 3, jitter: 0.5 },
};

function buildWood(stil, I, r, color) {
  const st = ODUN_STIL[stil];
  const H = Math.min((I.waterTop - I.y0) * 0.78, 38);
  const g = new THREE.Group();
  if (!barkCache) { barkCache = barkTex(); barkCache.colorSpace = THREE.SRGBColorSpace; }
  const mat = underwater(new THREE.MeshStandardMaterial({ color, map: barkCache, roughness: 0.95, bumpMap: barkCache, bumpScale: 1.5 }), { caustics: true });
  const tips = [];
  const add = (curve, r0, r1) => {
    const m = new THREE.Mesh(taperedTube(curve, r0, r1), mat);
    m.castShadow = m.receiveShadow = true;
    g.add(m);
  };
  const grow = (start, dir, len, r0, r1, depth) => {
    const curve = branchCurve(r, start, dir, len, st.jitter);
    add(curve, r0, r1);
    const end = curve.getPointAt(1);
    tips.push(end);
    if (depth <= 0) return;
    const kids = st.altKisa ? 2 : 1 + Math.floor(r() * 2);
    for (let k = 0; k < kids; k++) {
      const t = 0.45 + r() * 0.45, from = curve.getPointAt(t), tan = curve.getTangentAt(t);
      const side = new THREE.Vector3(r() - 0.5, 0.4 + r() * 0.5, r() - 0.5).normalize();
      const nd = tan.clone().lerp(side, 0.6).normalize();
      grow(from, nd, len * (st.altKisa ? 0.25 : 0.55 + r() * 0.2), lerp(r0, r1, t) * 0.7, r1 * 0.6, depth - 1);
    }
  };

  if (st.yatay) {
    const span = Math.min(I.L * 0.5, 45);
    const a = r() * Math.PI;
    const dir = new THREE.Vector3(Math.cos(a), 0.18, Math.sin(a) * 0.4);
    const start = dir.clone().multiplyScalar(-span / 2).setY(st.r0 * 0.5);
    const curve = branchCurve(r, start, dir, span, st.jitter);
    add(curve, st.r0, st.r1);
    for (let k = 0; k < (st.kok ? between(r, st.kok) : 3); k++) {
      const t = 0.1 + r() * 0.8, from = curve.getPointAt(t);
      const d = st.kok ? new THREE.Vector3(r() - 0.5, -0.6, r() - 0.5) : new THREE.Vector3(r() - 0.5, 0.8, r() - 0.5);
      if (st.kok) {
        const c = branchCurve(r, from, d, 6 + r() * 8, 0.7);
        add(c, st.r1 * 0.9, 0.1);
      } else {
        grow(from, d, H * between(r, [0.2, 0.35]), st.r1 * 0.9, 0.3, st.alt - 1);
      }
    }
    if (st.kok) for (let k = 0; k < 3; k++) {
      const t = 0.3 + r() * 0.5;
      grow(curve.getPointAt(t), new THREE.Vector3(r() - 0.5, 1, r() - 0.5), H * 0.35, st.r1 * 0.8, 0.12, 1);
    }
  } else if (st.agac) {
    const trunk = branchCurve(r, new THREE.Vector3(0, -0.5, 0), new THREE.Vector3(0.15, 1, 0.05), H * 0.42, 0.25);
    add(trunk, st.r0, st.r1);
    const top = trunk.getPointAt(1);
    for (let k = 0; k < 3 + Math.floor(r() * 2); k++) {
      const a = (k / 4) * Math.PI * 2 + r();
      grow(top, new THREE.Vector3(Math.cos(a), 1.1, Math.sin(a) * 0.6), H * 0.4, st.r1, 0.12, st.alt - 1);
    }
  } else {
    const n = Math.round(between(r, st.kol));
    for (let k = 0; k < n; k++) {
      const a = r() * Math.PI * 2, tilt = THREE.MathUtils.degToRad(between(r, st.egim));
      const dir = new THREE.Vector3(Math.sin(tilt) * Math.cos(a), Math.cos(tilt), Math.sin(tilt) * Math.sin(a) * 0.6);
      grow(new THREE.Vector3((r() - 0.5) * 3, -0.3, (r() - 0.5) * 2), dir, H * between(r, st.boy), st.r0, st.r1, st.alt - 1);
    }
  }
  // Akvaryumun iç sınırlarına sığdır
  const box = new THREE.Box3().setFromObject(g);
  const size = box.getSize(new THREE.Vector3());
  const fit = Math.min(1, (I.L - 4) / size.x, (I.W - 4) / size.z, (I.waterTop - I.y0 - 2) / Math.max(1, size.y));
  g.scale.setScalar(fit);
  g.userData.tips = tips.map(t => t.multiplyScalar(fit));
  g.userData.radius = Math.max(size.x, size.z) * fit / 2;
  return g;
}

/* ---------- Bitki modelleri ---------- */

// tip: rozet | serit | govde | hali | yosun | yuzen | top · bicim: yaprak şekli · sapO: yaprak sapının oranı
// damar: tuysu | paralel | ag · tuy: ince parçalı yaprağın saydamlık dokusu
// taban: 'tas' | 'kutuk' → epifit bitkiler taş ya da kütük üzerinde; akvaryumda taş/kök varsa onların üzerine tutturulur
const BITKI_3D = {
  'anubias-nana':        { tip: 'rozet', adet: 9, boy: [4, 7], en: 0.55, egim: [35, 70], renk: '#2f5a2c', uc: '#3f7036', taban: 'tas', bicim: 'oval', sapO: 0.3, parlak: 0.32 },
  'anubias-barteri':     { tip: 'rozet', adet: 9, boy: [10, 16], en: 0.5, egim: [25, 60], renk: '#2f5a2c', uc: '#3f7036', taban: 'tas', bicim: 'kalp', sapO: 0.4, parlak: 0.32 },
  'anubias-coffeefolia': { tip: 'rozet', adet: 9, boy: [8, 12], en: 0.5, egim: [30, 60], renk: '#34552c', uc: '#7a4a2b', taban: 'tas', bicim: 'oval', sapO: 0.32, dalga: 0.035, dalgaSik: 6, parlak: 0.32 },
  'java-egreltisi':      { tip: 'rozet', adet: 11, boy: [12, 20], en: 0.17, egim: [10, 40], renk: '#3a6630', uc: '#5b8a3f', taban: 'kutuk', bicim: 'mizrak', sapO: 0.1, damar: 'ag', dalga: 0.018 },
  'bolbitis':            { tip: 'rozet', adet: 10, boy: [10, 16], en: 0.32, egim: [20, 55], renk: '#23462a', uc: '#2f5a33', taban: 'kutuk', bicim: 'tam', tuy: 'egrelti', sapO: 0.2 },
  'java-yosunu':         { tip: 'yosun', boy: [3, 5], renk: '#3e6b2e', uc: '#5a8a3a', taban: 'kutuk' },
  'christmas-yosunu':    { tip: 'yosun', boy: [3, 5], renk: '#355f2a', uc: '#4f8036', taban: 'kutuk' },
  'cryptocoryne-wendtii':{ tip: 'rozet', adet: 12, boy: [7, 11], en: 0.3, egim: [20, 55], renk: '#55572c', uc: '#7a4a2a', dalga: true, sapO: 0.28, dalgaSik: 6 },
  'bucephalandra':       { tip: 'rozet', adet: 10, boy: [3, 5], en: 0.4, egim: [30, 65], renk: '#34493a', uc: '#6b3f52', taban: 'tas', bicim: 'oval', sapO: 0.18, dalga: 0.02, parlak: 0.28 },
  'amazon-kilicotu':     { tip: 'rozet', adet: 14, boy: [20, 34], en: 0.22, egim: [15, 50], renk: '#3f7a36', uc: '#5a9446', sapO: 0.34, damar: 'paralel' },
  'vallisneria':         { tip: 'serit', adet: 12, boy: [30, 55], en: 1.0, renk: '#4f8a3a', uc: '#76a84e' },
  'aponogeton':          { tip: 'serit', adet: 9, boy: [25, 42], en: 1.6, dalga: true, renk: '#4f873a', uc: '#79a652' },
  'limnophila-sessiliflora': { tip: 'govde', sap: 6, boy: [28, 40], ara: 1.1, yaprak: 8, yBoy: 2.2, yEn: 0.09, renk: '#6fa243', uc: '#8cc04f', tuy: 'tuy', tuyEn: 0.95 },
  'hygrophila-polysperma':   { tip: 'govde', sap: 5, boy: [25, 35], ara: 1.4, yaprak: 2, yBoy: 2.6, yEn: 0.42, renk: '#5f8f3d', uc: '#8aa84a', bicim: 'mizrak' },
  'hygrophila-difformis':    { tip: 'govde', sap: 5, boy: [20, 30], ara: 1.6, yaprak: 2, yBoy: 3.2, yEn: 0.55, renk: '#6c9d44', uc: '#86b451', tuy: 'egrelti', tuyEn: 0.8 },
  'egeria-densa':            { tip: 'govde', sap: 6, boy: [30, 50], ara: 0.7, yaprak: 4, yBoy: 1.8, yEn: 0.2, renk: '#447d36', uc: '#5f9c43', bicim: 'serit', kivrim: 1.6 },
  'hornwort':                { tip: 'govde', sap: 5, boy: [30, 50], ara: 1.0, yaprak: 8, yBoy: 2.0, yEn: 0.06, renk: '#355f2c', uc: '#4c7c37', tuy: 'tuy', tuyEn: 0.55 },
  'salvinia':            { tip: 'yuzen', yaprak: 22, yBoy: 0.9, yuvarlak: 0.75, renk: '#6f9c3f', uc: '#86b24c' },
  'limnobium':           { tip: 'yuzen', yaprak: 10, yBoy: 1.6, yuvarlak: 1, kok: true, renk: '#4f8a3a', uc: '#5f9c43' },
  'marimo':              { tip: 'top', boy: [2, 3], renk: '#3a7430' },
  'monte-carlo':         { tip: 'hali', yBoy: 0.4, yuvarlak: 1, yukseklik: 1.6, renk: '#5fb043', uc: '#76c754' },
  'hc-cuba':             { tip: 'hali', yBoy: 0.25, yuvarlak: 0.9, yukseklik: 1.2, renk: '#6cc24b', uc: '#86d85f' },
  'glossostigma':        { tip: 'hali', yBoy: 0.45, yuvarlak: 0.6, yukseklik: 2, renk: '#5aab42', uc: '#72c252' },
  'utricularia-graminifolia': { tip: 'hali', yBoy: 1.2, yuvarlak: 0.12, yukseklik: 2.2, renk: '#6cbf4a', uc: '#8bd765' },
  'riccia':              { tip: 'yosun', boy: [2, 3.5], renk: '#7ec84c', uc: '#9ade64', taban: 'tas' },
  'cuce-saz':            { tip: 'serit', adet: 45, boy: [3, 6], en: 0.12, yayilim: 2.2, renk: '#5aa33e', uc: '#86c45a' },
  'staurogyne-repens':   { tip: 'govde', sap: 7, boy: [4, 6], ara: 0.6, yaprak: 2, yBoy: 1.5, yEn: 0.4, yayilim: 2.5, renk: '#4f9a3a', uc: '#6db64b', bicim: 'mizrak' },
  'pogostemon-helferi':  { tip: 'rozet', adet: 16, boy: [3, 5], en: 0.2, egim: [55, 85], renk: '#5d8f36', uc: '#79aa45', dalga: true, bicim: 'serit', dalgaSik: 7 },
  'hydrocotyle-tripartita': { tip: 'hali', yBoy: 0.55, yuvarlak: 1, yukseklik: 3, renk: '#5fae40', uc: '#7ac650', lob: 3 },
  'hemianthus-micranthemoides': { tip: 'govde', sap: 8, boy: [15, 25], ara: 0.6, yaprak: 3, yBoy: 0.7, yEn: 0.45, renk: '#6cb143', uc: '#8ccc58' },
  'rotala-rotundifolia': { tip: 'govde', sap: 7, boy: [22, 32], ara: 0.9, yaprak: 2, yBoy: 1.3, yEn: 0.35, renk: '#6f9d45', uc: '#d9707a', bicim: 'oval' },
  'rotala-hra':          { tip: 'govde', sap: 7, boy: [22, 32], ara: 0.9, yaprak: 2, yBoy: 1.3, yEn: 0.35, renk: '#b86a3a', uc: '#e0553b', bicim: 'mizrak' },
  'rotala-wallichii':    { tip: 'govde', sap: 7, boy: [22, 32], ara: 0.8, yaprak: 8, yBoy: 1.3, yEn: 0.06, renk: '#a0606b', uc: '#e46a8a', tuy: 'tuy', tuyEn: 0.4 },
  'ludwigia-repens':     { tip: 'govde', sap: 5, boy: [22, 32], ara: 1.4, yaprak: 2, yBoy: 2.2, yEn: 0.55, renk: '#7d3b32', uc: '#b0463b', bicim: 'mizrak' },
  'ludwigia-palustris':  { tip: 'govde', sap: 5, boy: [22, 32], ara: 1.4, yaprak: 2, yBoy: 2.0, yEn: 0.5, renk: '#6e7a3a', uc: '#b04a3b', bicim: 'mizrak' },
  'alternanthera-mini':  { tip: 'govde', sap: 6, boy: [6, 10], ara: 0.7, yaprak: 2, yBoy: 1.5, yEn: 0.4, renk: '#6f2233', uc: '#9b2e45', bicim: 'mizrak', dalga: true },
  'bacopa-caroliniana':  { tip: 'govde', sap: 5, boy: [22, 32], ara: 1.3, yaprak: 2, yBoy: 2.0, yEn: 0.5, renk: '#6f9a4a', uc: '#b07a4a', bicim: 'kasik', kalin: 0.2 },
  'cabomba':             { tip: 'govde', sap: 6, boy: [28, 40], ara: 1.1, yaprak: 10, yBoy: 2.0, yEn: 0.05, renk: '#72a646', uc: '#8cc056', tuy: 'tuy', tuyEn: 1.05 },
};

// Yerleşim bilgisinden (ör. "Orta / arka") akvaryumdaki derinlik aralığını çıkarır: 0 = ön cam, 1 = arka cam
function zone(yerlesim) {
  const s = yerlesim.toLocaleLowerCase('tr');
  if (s.startsWith('yüzer')) return { yuzen: true };
  if (s.includes('halı')) return { z: [0.05, 0.35] };
  const bands = { 'ön': [0.05, 0.35], 'orta': [0.35, 0.65], 'arka': [0.65, 0.95], 'kütük': [0.3, 0.7] };
  const parts = s.split('/').map(x => x.trim().split(' ')[0]).filter(x => bands[x]);
  if (!parts.length) return { z: [0.2, 0.8] };
  return { z: [Math.min(...parts.map(p => bands[p][0])), Math.max(...parts.map(p => bands[p][1]))] };
}

// Yaprak damar dokusu (açık gri; bitki rengiyle çarpılır) + aynı damarlardan kabartma.
// tur: tuysu (anubias, kripto) | paralel (kılıç otu, vallisneria) | ag (java eğreltisi)
const damarBellek = new Map();
function damarDokusu(tur) {
  if (damarBellek.has(tur)) return damarBellek.get(tur);
  const w = 128, h = 256, r = rng(9), yuk = document.createElement('canvas');
  yuk.width = w; yuk.height = h;
  const y = yuk.getContext('2d');
  y.fillStyle = '#707070'; y.fillRect(0, 0, w, h);
  const map = canvasTexture(w, h, x => {
    x.fillStyle = '#c4cbb8'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 60; i++) {   // hücre öbekleri: açık ve koyu lekeler
      const px = r() * w, py = r() * h, rad = 8 + r() * 26, g = x.createRadialGradient(px, py, 0, px, py, rad);
      g.addColorStop(0, r() > 0.5 ? 'rgba(236,240,205,.22)' : 'rgba(70,84,60,.2)'); g.addColorStop(1, 'rgba(120,130,110,0)');
      x.fillStyle = g; x.fillRect(px - rad, py - rad, rad * 2, rad * 2);
    }
    for (let i = 0; i < 1500; i++) { x.fillStyle = `rgba(${r() > 0.5 ? '255,255,235' : '30,40,25'},.07)`; x.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
    const damar = (yol, kalin, guc) => {
      x.strokeStyle = `rgba(250,250,214,${guc})`; x.lineWidth = kalin; x.beginPath(); yol(x); x.stroke();
      y.strokeStyle = `rgba(220,220,220,${Math.min(1, guc * 1.3)})`; y.lineWidth = kalin * 1.4; y.beginPath(); yol(y); y.stroke();
    };
    if (tur === 'paralel') {
      for (let k = -4; k <= 4; k++) damar(c => { for (let i = 0; i <= 24; i++) { const t = i / 24; c.lineTo(w / 2 + k * w * 0.115 * Math.pow(Math.sin(Math.PI * clamp(t, 0.02, 0.98)), 0.5), h * (1 - t)); } }, k ? 1.4 : 3.4, k ? 0.45 : 0.85);
      for (let i = 0; i < 40; i++) { const yy = h * i / 40; damar(c => { c.moveTo(w * 0.05, yy - 5); c.lineTo(w * 0.5, yy + 5); c.lineTo(w * 0.95, yy - 5); }, 0.8, 0.16); }
    } else if (tur === 'ag') {
      for (let i = 0; i < 26; i++) for (const s of [-1, 1]) { const yy = h * i / 24 + r() * 6; damar(c => { c.moveTo(w / 2, yy); c.bezierCurveTo(w / 2 + s * w * 0.15, yy - 14, w / 2 + s * w * 0.3, yy + 6 * r(), w / 2 + s * w * 0.5, yy - 16 - r() * 10); }, 1.1, 0.34); }
      for (const s of [-1, 1]) for (let k = 1; k <= 4; k++) damar(c => { for (let i = 0; i <= 30; i++) c.lineTo(w / 2 + s * w * 0.11 * k + Math.sin(i * 1.7 + k * 2) * 3, h * i / 30); }, 0.9, 0.24);
      damar(c => { c.moveTo(w / 2, h); c.lineTo(w / 2, 0); }, 4.5, 0.55);
    } else {
      for (let i = 0; i < 13; i++) for (const s of [-1, 1]) { const yy = h * (1 - i / 13) - 4; damar(c => { c.moveTo(w / 2, yy); c.quadraticCurveTo(w / 2 + s * w * 0.26, yy - 10, w / 2 + s * w * 0.5, yy - 38); }, 1.5, 0.42); }
      for (let i = 0; i < 26; i++) for (const s of [-1, 1]) { const yy = h * (1 - i / 26); damar(c => { c.moveTo(w / 2, yy); c.quadraticCurveTo(w / 2 + s * w * 0.26, yy - 8, w / 2 + s * w * 0.5, yy - 34); }, 0.7, 0.2); }
      damar(c => { c.moveTo(w / 2, h); c.lineTo(w / 2, 0); }, 3.6, 0.9);
    }
    const g = x.createLinearGradient(0, 0, w, 0);
    g.addColorStop(0, 'rgba(30,40,25,.42)'); g.addColorStop(0.14, 'rgba(30,40,25,0)'); g.addColorStop(0.86, 'rgba(30,40,25,0)'); g.addColorStop(1, 'rgba(30,40,25,.42)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  }, { repeat: false });
  const res = { map, normal: normalFromCanvas(yuk, 1.5) };
  damarBellek.set(tur, res);
  return res;
}

// Saydamlık dokusu: ince parçalı yapraklar. tur: tuy (limnophila, cabomba) | egrelti (bolbitis) | yosun | kok
const tuyBellek = new Map();
function tuyDokusu(tur) {
  if (tuyBellek.has(tur)) return tuyBellek.get(tur);
  const t = canvasTexture(128, 256, (x, w, h) => {
    const r = rng(hashStr(tur));
    x.fillStyle = '#000'; x.fillRect(0, 0, w, h);
    x.strokeStyle = x.fillStyle = '#fff'; x.lineCap = 'round';
    const cizgi = (kalin, ...n) => { x.lineWidth = kalin; x.beginPath(); x.moveTo(n[0], n[1]); x.quadraticCurveTo(n[2], n[3], n[4], n[5]); x.stroke(); };
    cizgi(tur === 'egrelti' ? 9 : 7, w / 2, h, w / 2 + 3, h / 2, w / 2, 8);
    if (tur === 'tuy' || tur === 'kok') {
      const n = tur === 'kok' ? 22 : 11;
      for (let i = 0; i < n; i++) for (const s of [-1, 1]) {
        const k = (i + 0.6) / n, yy = h * (1 - k * 0.92), b = w * 0.47 * Math.pow(Math.sin(Math.PI * (0.12 + 0.8 * k)), 0.6) * (0.85 + r() * 0.25), e = tur === 'kok' ? 0.25 : 0.75;
        cizgi(tur === 'kok' ? 3 : 5.5, w / 2, yy, w / 2 + s * b * 0.5, yy - b * e * 0.3, w / 2 + s * b, yy - b * e);
        if (tur === 'tuy') { cizgi(4.5, w / 2 + s * b * 0.45, yy - b * 0.22, w / 2 + s * b * 0.6, yy - b * 0.6, w / 2 + s * b * 0.62, yy - b * 0.95); cizgi(4, w / 2 + s * b * 0.55, yy - b * 0.3, w / 2 + s * b * 0.8, yy - b * 0.22, w / 2 + s * b * 0.98, yy - b * 0.3); }
      }
    } else if (tur === 'egrelti') {
      for (let i = 0; i < 8; i++) for (const s of [-1, 1]) {
        const k = (i + 0.7) / 8.4, yy = h * (1 - k * 0.93), b = w * 0.47 * Math.pow(Math.sin(Math.PI * (0.2 + 0.72 * k)), 0.8);
        x.save(); x.translate(w / 2, yy); x.rotate(s * (0.95 - k * 0.25)); x.beginPath(); x.moveTo(0, 6);
        x.bezierCurveTo(s * 5 - 13, -b * 0.4, -9, -b * 0.95, 0, -b * 1.1); x.bezierCurveTo(9, -b * 0.95, s * 5 + 13, -b * 0.4, 0, 6); x.fill(); x.restore();
      }
      x.beginPath(); x.ellipse(w / 2, 22, 10, 22, 0, 0, 7); x.fill();
    } else {
      const dal = (px, py, aci, boy, kalin, kat) => {
        for (let i = 0; i <= 9; i++) {
          const k = i / 9, qx = px + Math.sin(aci) * boy * k, qy = py - Math.cos(aci) * boy * k;
          for (const s of [-1, 1]) { x.save(); x.translate(qx, qy); x.rotate(aci + s * (0.7 + r() * 0.3)); x.beginPath(); x.ellipse(0, -kalin * 1.5, kalin * 0.8, kalin * 1.9 * (1.1 - k * 0.5), 0, 0, 7); x.fill(); x.restore(); }
          if (kat && i > 0 && i < 9) dal(qx, qy, aci + (i % 2 ? 1 : -1) * (0.85 + r() * 0.3), boy * (0.42 - k * 0.22), kalin * 0.8, kat - 1);
        }
      };
      dal(w / 2, h - 2, 0, h - 16, 5, 1);
    }
  }, { repeat: false, srgb: false });
  tuyBellek.set(tur, t);
  return t;
}

// Yaprak enine biçimleri: t = 0 taban, 1 uç
const _sin = t => Math.max(0, Math.sin(Math.PI * clamp(t, 0, 1)));
const BICIM = {
  oval: t => Math.pow(_sin(Math.pow(t, 0.85)), 0.8),
  kalp: t => Math.min(1, Math.sqrt(t * 7)) * Math.pow(Math.max(0, 1 - Math.pow(t, 2.1)), 0.85),
  mizrak: t => Math.pow(_sin(Math.pow(t, 0.62)), 0.95),
  serit: t => Math.min(1, 0.5 + t * 5) * Math.pow(Math.max(0, 1 - Math.pow(t, 3)), 0.6),
  kasik: t => Math.pow(_sin(Math.pow(t, 1.4)), 0.75),
  tam: () => 1, // biçimini saydamlık dokusundan alanlar
};

// Yaprak: tabanı (0,0,0), boyu 1, uca doğru dışa (+z) kıvrılır. sap: yaprak sapının oranı
const leafCache = new Map();
function leafGeometry(o) {
  const key = JSON.stringify(o);
  if (leafCache.has(key)) return leafCache.get(key);
  const { en, bicim = 'oval', sap = 0, kivrim = 0.35, v = 0.25, dalga = 0, sik = 4, burgu = 0, nx = 4, ny = 9 } = o;
  const P = [], uv = [], T = [], ix = [];
  let y = 0, z = 0;
  for (let i = 0; i <= ny; i++) {
    const t = i / ny, aci = kivrim * 1.7 * Math.pow(t, 1.4), ca = Math.cos(aci), sa = Math.sin(aci);
    if (i) { y += ca / ny; z += sa / ny; }
    const b = sap ? Math.max(0, (t - sap) / (1 - sap)) : t;
    const w = sap && t <= sap ? 0.011 : Math.max(b < 0.5 ? 0.011 : 0.0015, BICIM[bicim](b) * en / 2);
    for (let j = 0; j <= nx; j++) {
      const u = j / nx * 2 - 1, x = u * w, d = b * sik * Math.PI * 2;
      const kat = -Math.abs(x) * v + (Math.sin(d + u) * dalga * u * u) * Math.min(1, b * 4) * (1 - b * 0.4);
      const bt = burgu * t;
      P.push(x * Math.cos(bt), y - sa * kat, z + ca * kat + x * Math.sin(bt));
      uv.push(sap && t <= sap ? 0.5 : (u * 0.97) / 2 + 0.5, sap && t <= sap ? 0.02 : b);
      T.push(t, t, t);
    }
  }
  for (let i = 0; i < ny; i++) for (let j = 0; j < nx; j++) { const a = i * (nx + 1) + j, c = a + nx + 1; ix.push(a, a + 1, c, a + 1, c + 1, c); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  geo.setAttribute('t', new THREE.Float32BufferAttribute(T, 3));
  geo.setIndex(ix);
  geo.computeVertexNormals();
  geo.userData.shared = true;
  leafCache.set(key, geo);
  return geo;
}

// Küçük yuvarlak yaprak (halı bitkileri, yüzen bitkiler): hafif çanak, istenirse loblu
function diskGeo({ yuvarlak = 1, canak = 0.18, lob = 0, dilim = 10 } = {}) {
  const P = [0, 0.5, 0], ix = [];
  for (const [h, q] of [[1, 0.6], [2, 1]]) for (let i = 0; i < dilim; i++) {
    const a = i / dilim * Math.PI * 2, k = q * 0.5 * (lob ? 1 - 0.22 * Math.pow(Math.abs(Math.cos(a * lob / 2)), 6) : 1);
    P.push(Math.sin(a) * k * yuvarlak, 0.5 - Math.cos(a) * k, -canak * q * q * 0.5);
    const c = 1 + (h - 1) * dilim + i, d = 1 + (h - 1) * dilim + (i + 1) % dilim;
    if (h === 1) ix.push(0, c, d); else ix.push(c - dilim, c, d, c - dilim, d, d - dilim);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(P.flatMap((_, i) => (i % 3 ? [] : [P[i] / yuvarlak + 0.5, P[i + 1]])), 2));
  geo.setAttribute('t', new THREE.Float32BufferAttribute(new Array(P.length).fill(0.6), 3));
  geo.setIndex(ix);
  geo.computeVertexNormals();
  return geo;
}

function leafMaterial(base, tip, { sway = true, damar = 'tuysu', tuy = null, parlak = 0.45 } = {}) {
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: parlak, metalness: 0 });
  if (tuy) { m.alphaMap = tuyDokusu(tuy); m.alphaTest = 0.32; m.alphaToCoverage = true; } else if (damar) {
    const d = damarDokusu(damar);
    m.map = d.map; m.normalMap = d.normal; m.normalScale.set(0.55, 0.55);
    m.color.setScalar(1.3); // damar dokusunun kararttığı kadar aç
  }
  return underwater(m, { caustics: true, sway, translucent: true, gradient: [base, tip] });
}

// Aynı geometriyi çok sayıda kopyalamak için InstancedMesh üretir. renkler: kopya başına THREE.Color (yoksa hafif ton farkı)
function instanced(geo, mat, mats, colorJitter = 0.12, r = Math.random, renkler = null) {
  const mesh = new THREE.InstancedMesh(geo, mat, mats.length);
  const col = new THREE.Color();
  mats.forEach((m, i) => {
    mesh.setMatrixAt(i, m);
    const k = 1 - colorJitter / 2 + r() * colorJitter;
    if (renkler) col.copy(renkler[i]).multiplyScalar(k);
    else col.setRGB(k * (1 + (r() - 0.5) * colorJitter * 0.7), k, k * (1 - r() * colorJitter * 0.5));
    mesh.setColorAt(i, col);
  });
  mesh.instanceMatrix.needsUpdate = true;
  mesh.castShadow = mesh.receiveShadow = true;
  return mesh;
}

const _q = new THREE.Quaternion(), _e = new THREE.Euler(), _v = new THREE.Vector3(), _s = new THREE.Vector3();
function mat4(x, y, z, rx, ry, rz, sx, sy = sx, sz = sx) {
  return new THREE.Matrix4().compose(_v.set(x, y, z), _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ')), _s.set(sx, sy, sz));
}
// Yaprağı n yönüne dik çıkacak şekilde yerleştirir (yosun, marimo)
const _y = new THREE.Vector3(0, 1, 0), _q2 = new THREE.Quaternion();
function yonlu(p, n, r, dagil, s) {
  _v.set(n.x + (r() - 0.5) * dagil, n.y + (r() - 0.5) * dagil, n.z + (r() - 0.5) * dagil).normalize();
  _q.setFromUnitVectors(_y, _v).multiply(_q2.setFromAxisAngle(_y, r() * Math.PI * 2));
  return new THREE.Matrix4().compose(p, _q, _s.set(s, s, s));
}

// Eğri gövdeler/kökler: tek geometride birleşik ince borular. yollar: [{ f(k) -> Vector3, r0, r1 }]
function boruGeo(yollar, halka = 9, kenar = 5) {
  const P = [], N = [], ix = [], a = new THREE.Vector3();
  yollar.forEach(({ f, r0, r1 }) => {
    const bas = P.length / 3;
    for (let i = 0; i <= halka; i++) {
      const k = i / halka, c = f(k), rad = lerp(r0, r1, k);
      for (let j = 0; j < kenar; j++) { const t = j / kenar * Math.PI * 2; a.set(Math.cos(t), 0, Math.sin(t)); N.push(a.x, 0, a.z); P.push(c.x + a.x * rad, c.y, c.z + a.z * rad); }
      if (i) for (let j = 0; j < kenar; j++) { const q = bas + (i - 1) * kenar + j, w = bas + (i - 1) * kenar + (j + 1) % kenar; ix.push(q, q + kenar, w, w, q + kenar, w + kenar); }
    }
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setIndex(ix);
  return g;
}

const ALTIN = Math.PI * (3 - Math.sqrt(5)), DER = THREE.MathUtils.degToRad;

// Taşsız/köksüz akvaryumda epifit bitkinin tutunacağı küçük taş ya da kök parçası
function kucukTaban(tur, r) {
  const g = new THREE.Group(), tas = tur === 'tas', model = hazirModel.get(tas ? 'tas-seiryu' : 'odun-malezya');
  let ornek;
  if (model) {
    const p = model.parcalar[0], s = (tas ? 6 : 15) / p.boy.x * (0.9 + r() * 0.25);
    const m = new THREE.Mesh(p.geo, p.mat);
    m.scale.setScalar(s); m.rotation.y = tas ? r() * 6.28 : (r() - 0.5) * 0.7; m.castShadow = m.receiveShadow = true; m.updateMatrix();
    g.add(m);
    ornek = p.ornek.map(o => ({ p: o.p.clone().applyMatrix4(m.matrix), n: o.n.clone().transformDirection(m.matrix) }));
  } else {
    const m = tas ? buildRock('seiryu', 1.6 + r() * 1.2, r) : buildWood('malezya', { L: 30, W: 20, y0: 0, waterTop: 14 }, r, '#4a3324');
    if (tas) m.position.y = 0.3; else m.scale.multiplyScalar(0.45);
    g.add(m); g.updateMatrixWorld(true);
    const v = new THREE.Vector3();
    ornek = [];
    m.traverse(o => { if (o.isMesh) { const q = o.geometry.attributes; for (let i = 0; i < q.position.count; i += 7) ornek.push({ p: v.fromBufferAttribute(q.position, i).applyMatrix4(o.matrixWorld).clone(), n: v.fromBufferAttribute(q.normal, i).transformDirection(o.matrixWorld).clone() }); } });
  }
  const ust = ornek.filter(o => o.n.y > 0.5);
  const tepe = (ust.length ? ust : ornek).reduce((m, o) => (o.p.y - Math.hypot(o.p.x, o.p.z) * 0.25 > m.p.y - Math.hypot(m.p.x, m.p.z) * 0.25 ? o : m));
  return { obj: g, tepe, ornek };
}

// Bir bitki kümesi oluşturur. maxH: suyun altında kalabileceği en fazla yükseklik (cm).
// ornek: epifitin/yosunun tutunduğu yüzeyin noktaları (bitkiye göre konum). seyrek: kalabalık akvaryumda 1'den küçük
function buildPlant(foto, r, maxH, { ornek = null, seyrek = 1 } = {}) {
  const d = BITKI_3D[foto], g = new THREE.Group();
  if (!d) return g;
  const yerel = !!d.taban, merkez = new THREE.Vector3();
  const mat = (o = {}) => leafMaterial(d.renk, d.uc || d.renk, { sway: yerel ? 'yaprak' : true, damar: d.damar, tuy: d.tuy, parlak: d.parlak ?? 0.45, ...o });
  if (d.taban && !ornek) {
    const t = kucukTaban(d.taban, r);
    g.add(t.obj);
    merkez.copy(t.tepe.p);
    ornek = t.ornek;
  }
  const c0 = new THREE.Color(), beyaz = new THREE.Color('#ffffff'), eski = new THREE.Color('#e3c98a'), genc = new THREE.Color('#e9ffd0');

  if (d.tip === 'rozet') {
    const n = d.adet, kume = [[], []], renk = [[], []], boyOrt = (d.boy[0] + d.boy[1]) / 2;
    const rl = d.taban ? clamp(boyOrt * 0.3, 0.7, 3) : 0, ryon = r() * Math.PI;
    for (let i = 0; i < n; i++) {
      const q = n > 1 ? i / (n - 1) : 0; // 0: ortadaki genç yaprak, 1: dıştaki yaşlı yaprak
      const len = Math.min(between(r, d.boy) * lerp(0.62, 1, Math.sqrt(q)), maxH * 0.92);
      const tilt = DER(lerp(d.egim[0], d.egim[1], q) + (r() - 0.5) * 14);
      const k = d.taban ? (i % n) / n - 0.5 : 0, ofs = d.taban ? 0.1 : 0.12 + q * 0.35, yaw = i * ALTIN + (r() - 0.5) * 0.5;
      const s = r() > 0.45 ? 1 : 0;
      kume[s].push(mat4(merkez.x + Math.cos(ryon) * k * rl + Math.sin(yaw) * ofs, merkez.y + 0.06, merkez.z + Math.sin(ryon) * k * rl + Math.cos(yaw) * ofs, tilt, yaw, (r() - 0.5) * 0.35, len));
      renk[s].push(c0.clone().copy(beyaz).lerp(q < 0.25 ? genc : eski, q < 0.25 ? 0.7 : r() < 0.18 ? 0.55 : 0.08));
    }
    const m = mat(), ortak = { en: d.en, bicim: d.bicim || 'mizrak', sap: d.sapO || 0, dalga: d.dalga ? (d.dalga === true ? 0.028 : d.dalga) : 0.006, sik: d.dalgaSik || 4, nx: 4, ny: d.boy[1] > 8 ? 18 : 12 };
    [0.28, 0.62].forEach((kivrim, s) => { if (kume[s].length) g.add(instanced(leafGeometry({ ...ortak, kivrim: kivrim * (d.kivrim ?? 1), burgu: s ? 0.4 : -0.25 }), m, kume[s], 0.2, r, renk[s])); });
    if (d.taban) { // rizom (yatay gövde) ve tutunma kökleri
      const yol = [{ f: k => new THREE.Vector3(merkez.x + Math.cos(ryon) * (k - 0.5) * rl * 1.2, merkez.y + 0.05 + Math.sin(k * 5) * 0.05, merkez.z + Math.sin(ryon) * (k - 0.5) * rl * 1.2), r0: boyOrt * 0.016 + 0.08, r1: boyOrt * 0.012 + 0.05 }];
      for (let i = 0; i < 7; i++) { const a = r() * 6.28, b = 0.8 + r() * 1.4, o = (r() - 0.5) * rl; yol.push({ f: k => new THREE.Vector3(merkez.x + Math.cos(ryon) * o + Math.cos(a) * b * k, merkez.y + 0.05 - k * k * b * 0.75, merkez.z + Math.sin(ryon) * o + Math.sin(a) * b * k), r0: 0.045, r1: 0.02 }); }
      const rz = new THREE.Mesh(boruGeo(yol, 6, 5), underwater(new THREE.MeshStandardMaterial({ color: '#5c6a36', roughness: 0.8 }), { caustics: true }));
      rz.castShadow = true;
      g.add(rz);
    }
  } else if (d.tip === 'serit') {
    const spread = d.yayilim || 1.4, cim = d.en < 0.3, n = Math.round(d.adet * (cim ? 4 * seyrek : 1.7)), kume = [[], [], []], renk = [[], [], []];
    const en = d.en / Math.min((d.boy[0] + d.boy[1]) / 2, maxH);
    for (let i = 0; i < n; i++) {
      const len = Math.min(between(r, d.boy) * (0.7 + r() * 0.3), maxH * 0.99), a = r() * 6.28, u = Math.sqrt(r()) * spread, s = Math.floor(r() * 3);
      _q.setFromEuler(_e.set(DER((cim ? 4 : 1) + r() * (cim ? 26 : 12)), cim ? a + (r() - 0.5) : i * ALTIN, 0, 'YXZ'));
      kume[s].push(new THREE.Matrix4().compose(_v.set(Math.cos(a) * u, 0, Math.sin(a) * u * 0.7), _q, _s.set(len, len, len)));
      renk[s].push(c0.clone().copy(beyaz).lerp(r() < 0.14 ? eski : genc, r() * 0.45));
    }
    const m = mat({ damar: cim ? null : 'paralel' });
    [0.1, 0.32, 0.6].forEach((kivrim, s) => { if (kume[s].length) g.add(instanced(leafGeometry({ en: +en.toFixed(3), bicim: 'serit', kivrim, v: 0.12, dalga: d.dalga ? 0.012 : 0, sik: 8, burgu: (s - 1) * 1.6, nx: cim ? 1 : d.dalga ? 4 : 2, ny: cim ? 5 : d.dalga ? 30 : 14 }), m, kume[s], 0.18, r, renk[s])); });
  } else if (d.tip === 'govde') {
    const spread = d.yayilim || 2.6, yollar = [], kume = [[], []], renk = [[], []], a0 = new THREE.Color(d.renk), a1 = new THREE.Color(d.uc);
    const sap = Math.max(3, Math.round(d.sap * (d.yaprak === 2 ? 1.9 : 1.35) * seyrek)), karsi = d.yaprak === 2;
    for (let s = 0; s < sap; s++) {
      const h = Math.min(between(r, d.boy), maxH * 0.97) * (0.62 + 0.38 * Math.pow(r(), 0.6)), t0 = s * ALTIN + r(), u = Math.sqrt((s + 0.5) / sap) * spread;
      const bx = Math.cos(t0) * u, bz = Math.sin(t0) * u * 0.62, yon = t0 + (r() - 0.5), yat = 0.05 + r() * 0.1, f1 = r() * 6, gen = 0.12 + r() * 0.3;
      const f = k => new THREE.Vector3(bx + Math.cos(yon) * yat * h * Math.pow(k, 1.6) + Math.sin(k * 4.2 + f1) * gen * k, h * k, bz + Math.sin(yon) * yat * h * Math.pow(k, 1.6) + Math.cos(k * 3.6 + f1) * gen * k);
      yollar.push({ f, r0: d.kalin || 0.12, r1: (d.kalin || 0.12) * 0.55 });
      const nodes = Math.max(3, Math.floor(h / (d.ara * (karsi ? 0.72 : 1)))), dip = r() * 0.12 + 0.04;
      for (let n = 1; n <= nodes + 2; n++) {
        const k = Math.min(1, dip + (1 - dip) * (1 - Math.pow(1 - Math.min(1, n / nodes), 1.12))), p = f(k), uc = n > nodes - 2;
        const boy = d.yBoy * (0.62 + 0.45 * Math.min(1, k * 2.2)) * (uc ? 0.62 - (n - nodes + 2) * 0.09 : 1) * (0.88 + r() * 0.24);
        if (!uc && k < 0.3 && r() < 0.18) continue; // altta dökülmüş yapraklar
        for (let l = 0; l < d.yaprak; l++) {
          const yaw = l / d.yaprak * Math.PI * 2 + (karsi ? n * Math.PI / 2 + (r() - 0.5) * 0.4 : n * ALTIN);
          const tilt = DER(uc ? 34 - (n - nodes) * 9 : lerp(84, 56, k) + (r() - 0.5) * 16), v = r() > 0.5 ? 1 : 0;
          kume[v].push(mat4(p.x, p.y, p.z, tilt, yaw, (r() - 0.5) * 0.3, boy));
          renk[v].push(c0.clone().copy(a0).lerp(a1, clamp(Math.pow(p.y / (maxH * 0.85), 1.5) + (uc ? 0.35 : 0), 0, 1)).lerp(eski, k < 0.35 && r() < 0.2 ? 0.25 : 0).multiplyScalar((d.tuy ? 0.62 : 0.95) * lerp(0.5, uc ? 1.25 : 1.05, Math.pow(k, 0.7))));
        }
      }
    }
    const gm = new THREE.Mesh(boruGeo(yollar, 10, 5), underwater(new THREE.MeshStandardMaterial({ color: new THREE.Color(d.renk).lerp(a1, 0.35), roughness: 0.6 }), { caustics: true, sway: true }));
    gm.castShadow = true;
    g.add(gm);
    const lm = leafMaterial('#ffffff', '#ffffff', { damar: d.tuy ? null : d.damar, tuy: d.tuy, parlak: 0.5 });
    [0.2, 0.55].forEach((kivrim, v) => {
      const geo = d.tuy ? leafGeometry({ en: d.tuyEn || 0.75, bicim: 'tam', kivrim: kivrim * 0.8, v: 0.3, nx: 2, ny: 3 })
        : leafGeometry({ en: d.yEn * 2, bicim: d.bicim || 'oval', kivrim: kivrim * (d.kivrim ?? 1), v: 0.3, dalga: d.dalga ? 0.03 : 0.008, sik: 3, nx: 2, ny: d.yBoy > 1.6 ? 6 : 4 });
      if (kume[v].length) g.add(instanced(geo, lm, kume[v], 0.2, r, renk[v]));
    });
  } else if (d.tip === 'yosun') {
    // yüzeye tutunan gerçek yosun tutamları
    const R = 4.2 + r() * 1.6, yakin = (ornek || []).filter(o => o.n.y > -0.25 && o.p.distanceTo(merkez) < R), mats = [], renk = [];
    const n = Math.round(620 * Math.max(0.5, seyrek)), p = new THREE.Vector3(), a0 = new THREE.Color(d.renk), a1 = new THREE.Color(d.uc);
    for (let i = 0; i < n && yakin.length; i++) {
      const o = yakin[Math.floor(r() * yakin.length)], u = o.p.distanceTo(merkez) / R;
      if (r() < u * u * 0.8) continue;
      p.copy(o.p).add(_v.set((r() - 0.5) * 0.9, (r() - 0.3) * 0.35, (r() - 0.5) * 0.9));
      _v.copy(o.n); _v.y += 0.35;
      mats.push(yonlu(p, _v.clone().normalize(), r, 1.7, (0.75 + r() * 0.85) * (1.15 - u * 0.5) * (d.boy[1] / 4.5)));
      renk.push(c0.clone().copy(a0).lerp(a1, r()).multiplyScalar(0.62 + 0.55 * r()));
    }
    if (mats.length) g.add(instanced(leafGeometry({ en: 0.62, bicim: 'tam', kivrim: 0.6, v: 0.35, nx: 2, ny: 3 }), leafMaterial('#c9c9c9', '#ffffff', { sway: 'yaprak', damar: null, tuy: 'yosun', parlak: 0.8 }), mats, 0.15, r, renk));
  } else if (d.tip === 'top') {
    const n = 1 + Math.floor(r() * 2), mats = [], p = new THREE.Vector3(), nn = new THREE.Vector3();
    const top = underwater(new THREE.MeshStandardMaterial({ color: '#21421a', roughness: 1 }), { caustics: true }), kure = new THREE.IcosahedronGeometry(1, 3);
    for (let i = 0; i < n; i++) {
      const s = between(r, d.boy), cx = i * s * 2.15, cz = (r() - 0.5) * 2;
      const m = new THREE.Mesh(kure, top);
      m.scale.set(s * 0.93, s * 0.88, s * 0.93); m.position.set(cx, s * 0.86, cz); m.castShadow = true;
      g.add(m);
      for (let k = 0; k < 1500 * Math.max(0.5, seyrek); k++) {
        nn.set(r() - 0.5, r() - 0.5, r() - 0.5).normalize();
        mats.push(yonlu(p.set(cx + nn.x * s * 0.9, s * 0.86 + nn.y * s * 0.85, cz + nn.z * s * 0.9), nn.clone(), r, 1.9, 0.4 + r() * 0.25));
      }
    }
    g.add(instanced(leafGeometry({ en: 0.5, bicim: 'tam', kivrim: 0.4, nx: 1, ny: 2 }), leafMaterial('#2c5a22', '#5b9340', { sway: false, damar: null, tuy: 'tuy', parlak: 0.9 }), mats, 0.35, r));
  }
  return g;
}

// Halı bitkisi: sık küçük öbekler. yuzey(x, z): zemin yüksekliği
function buildHali(d, r, alan, yuzey, sinir, seyrek) {
  const cim = d.yuvarlak < 0.3, parca = [];
  for (let i = 0; i < (cim ? 9 : 8); i++) {
    const a = i * ALTIN, u = Math.sqrt((i + 0.5) / 8) * 0.85, h = d.yukseklik * (0.28 + 0.5 * (1 - u) + r() * 0.22);
    if (cim) { const q = leafGeometry({ en: 0.1, bicim: 'serit', kivrim: 0.45, v: 0.1, nx: 1, ny: 4 }).clone(); q.applyMatrix4(mat4(Math.cos(a) * u, 0, Math.sin(a) * u, DER(8 + r() * 28), a, 0, h * 1.35)); parca.push(q); continue; }
    const s = d.yBoy * (0.8 + r() * 0.5) * 1.25, q = diskGeo({ yuvarlak: d.yuvarlak, lob: d.lob || 0, dilim: d.lob ? 12 : 8 });
    q.translate(0, -0.1, 0);
    q.applyMatrix4(mat4(Math.cos(a) * u, h, Math.sin(a) * u, Math.PI / 2 + (r() - 0.5) * 0.9, a + r(), 0, s));
    parca.push(q);
    if (d.yBoy > 0.35) { const e = leafGeometry({ en: 0.05, bicim: 'tam', kivrim: 0, v: 0, nx: 1, ny: 1 }).clone(); e.applyMatrix4(mat4(Math.cos(a) * u, 0, Math.sin(a) * u, 0, a, 0, h)); parca.push(e); }
  }
  const geo = mergeGeometries(parca), mats = [];
  const n = Math.round(alan.pw * alan.pd * 0.785 * (cim ? 2.4 : 2.6) * Math.max(0.6, seyrek));
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2, u = Math.sqrt(r()), k = 1 + 0.16 * Math.sin(a * 3 + alan.x) + 0.1 * Math.sin(a * 7);
    if (u > 0.82 && r() < 0.45) continue; // kenarda seyrelsin
    const x = clamp(alan.x + Math.cos(a) * u * k * alan.pw / 2, -sinir.L / 2 + 0.9, sinir.L / 2 - 0.9), z = clamp(alan.z + Math.sin(a) * u * k * alan.pd / 2, -sinir.W / 2 + 0.9, sinir.W / 2 - 0.9);
    mats.push(mat4(x, yuzey(x, z) - 0.05, z, (r() - 0.5) * 0.3, r() * 6.28, (r() - 0.5) * 0.3, 0.75 + r() * 0.5));
  }
  const koyu = c => new THREE.Color(c).multiplyScalar(0.62);
  return instanced(geo, leafMaterial(koyu(d.renk), koyu(d.uc), { damar: null, parlak: 0.5 }), mats, 0.5, r);
}

// Yüzen bitki: su yüzeyinde yapraklar ve suya sarkan tüylü kökler
function buildFloating(foto, r) {
  const d = BITKI_3D[foto], g = new THREE.Group(), mats = [], kok = [], buyuk = !!d.kok;
  const oba = buyuk ? 3 : 7;
  for (let o = 0; o < oba; o++) {
    const a = o * ALTIN + r(), u = Math.sqrt((o + 0.4) / oba) * (buyuk ? 4.2 : 3.8), ox = Math.cos(a) * u, oz = Math.sin(a) * u, n = buyuk ? 6 : 4;
    for (let i = 0; i < n; i++) {
      const yaw = buyuk ? i * ALTIN : (i % 2) * Math.PI + a + (r() - 0.5) * 0.3, s = d.yBoy * (buyuk ? 1.25 : 1.35) * (0.75 + r() * 0.4), k = buyuk ? 0.25 : (i >> 1) * 0.95;
      mats.push(mat4(ox + Math.sin(a) * k, 0.06 + r() * 0.08, oz + Math.cos(a) * k, Math.PI / 2 - 0.1 - r() * 0.22, yaw, 0, s));
    }
    for (let i = 0; i < (buyuk ? 7 : 3); i++) kok.push(mat4(ox + (r() - 0.5) * 0.7, 0, oz + (r() - 0.5) * 0.7, Math.PI + (r() - 0.5) * 0.3, r() * 6.28, 0, buyuk ? 4 + r() * 5 : 1.4 + r() * 1.3));
  }
  g.add(instanced(diskGeo({ yuvarlak: d.yuvarlak, canak: buyuk ? 0.1 : 0.3, dilim: 14 }), leafMaterial(d.renk, d.uc, { sway: false, parlak: 0.4 }), mats, 0.25, r));
  const km = instanced(leafGeometry({ en: buyuk ? 0.16 : 0.4, bicim: 'tam', kivrim: 0.15, nx: 1, ny: 4 }), leafMaterial(buyuk ? '#d8d2b4' : '#6b5a34', buyuk ? '#b9b48c' : '#8a7444', { sway: false, damar: null, tuy: 'kok', parlak: 0.9 }), kok, 0.2, r);
  km.castShadow = false;
  g.add(km);
  return g;
}

/* ---------- Balıklar ---------- */

// Balık türleri ve bakım kuralları (sayfa uygunluk kontrolünde de kullanır).
// minLitre: altında önerilmez · rahatLitre: altında not düşülür · suru: önerilen en az sürü sayısı · maxAdet: en fazla adet
// boy: yetişkin boyu (cm) · bolge: yüzdüğü su katmanı (0 = zemin, 1 = yüzey)
export const BALIKLAR = [
  { id: 'betta', ad: 'Beta balığı', latin: 'Betta splendens', boy: 6, minLitre: 20, maxAdet: 1, sicaklik: '24–28 °C',
    aciklama: 'Uzun, dalgalı yüzgeçli, renkli labirent balığı. Su yüzeyinden hava da solur; sakin akıntı sever.',
    not: 'Tek erkek beta bulundurulur; iki erkek dövüşür.', bolge: [0.55, 0.92] },
  { id: 'neon', ad: 'Neon tetra', latin: 'Paracheirodon innesi', boy: 3.5, minLitre: 40, rahatLitre: 54, suru: 6, sicaklik: '22–26 °C',
    aciklama: 'Parlak mavi şeritli, arkası kırmızı küçük balık. Sürü halinde, orta su katmanında yüzer.',
    not: 'En az 6’lı sürü halinde bulundurun; tek başına strese girer.', bolge: [0.35, 0.7] },
  { id: 'lepistes', ad: 'Lepistes (Guppy)', latin: 'Poecilia reticulata', boy: 4, minLitre: 30, sicaklik: '22–28 °C',
    aciklama: 'Renkli yelpaze kuyruklu, hareketli ve canlı doğuran balık.',
    not: 'Erkek ve dişi bir aradaysa hızla çoğalır.', bolge: [0.5, 0.9] },
  { id: 'koridoras', ad: 'Panda koridoras', latin: 'Corydoras panda', boy: 4.5, minLitre: 40, rahatLitre: 54, suru: 6, sicaklik: '22–26 °C',
    aciklama: 'Zeminde bıyıklarıyla yiyecek arayan, barışçıl ve sürü halinde yaşayan dip balığı.',
    not: 'Sürü halinde (en az 6) bulundurun; bıyıkları için ince kum zemin tercih edilir.', bolge: [0, 0.12] },
  { id: 'japon', ad: 'Japon balığı', latin: 'Carassius auratus', boy: 15, minLitre: 75, rahatLitre: 120, sicaklik: '18–24 °C', serin: true,
    aciklama: 'Çift kuyruklu, tombul gövdeli yelpaze tipi. Yavaş yüzer, çok yer ve suyu çabuk kirletir.',
    not: 'Serin su balığıdır; güçlü filtre ister, yumuşak yapraklı bitkileri yiyebilir.', bolge: [0.2, 0.7] },
  { id: 'melek', ad: 'Melek balığı', latin: 'Pterophyllum scalare', boy: 15, minLitre: 100, rahatLitre: 150, sicaklik: '24–28 °C',
    aciklama: 'Siyah bantlı, uzun yüzgeçli zarif ciklet. Yüzgeçleri için yüksek akvaryum sever.',
    not: 'Büyüyünce neon gibi küçük balıkları yiyebilir; üreme döneminde bölgesini korur.', bolge: [0.35, 0.7] },
  { id: 'kilic', ad: 'Kılıçkuyruk', latin: 'Xiphophorus hellerii', boy: 10, minLitre: 80, rahatLitre: 110, sicaklik: '22–28 °C',
    aciklama: 'Erkeğinin kuyruğu kılıç gibi uzar. Hareketli, canlı doğuran ve bakımı kolay bir balık.',
    not: 'İyi sıçrar, kapak kullanın; erkek ve dişi bir aradaysa hızla çoğalır.', bolge: [0.4, 0.85] },
  { id: 'prenses', ad: 'Sarı prenses', latin: 'Labidochromis caeruleus', boy: 10, minLitre: 120, rahatLitre: 200, sicaklik: '24–27 °C', sert: true,
    aciklama: 'Parlak sarı gövdeli, siyah yüzgeç bantlı Malawi cikleti. Kayalar arasında dolaşmayı sever.',
    not: 'Sert ve alkali su ister; bol kayalık ve saklanma yeri sağlayın.', bolge: [0.15, 0.6] },
  { id: 'vatoz', ad: 'Vatoz (Ancistrus)', latin: 'Ancistrus sp.', boy: 13, minLitre: 80, rahatLitre: 110, sicaklik: '22–27 °C',
    aciklama: 'Emici ağzıyla cam ve dekordaki yosunu kazıyan, benekli dip balığı. Erkeğinin burnunda etli uzantılar olur.',
    not: 'Kemirmesi için kök, saklanması için mağara koyun; sebze ve tabletle de besleyin.', bolge: [0, 0.1] },
];

// Balık modelleri (assets/modeller/balik-*.glb): pullu gövde + ışınlı yüzgeçler. Yüzme hareketi gölgelendiricide yapılır.
// ton: rengi döndürme açısı (derece), her balık listeden rastgele birini alır. olcek: model -> cm
// hiz: cm/sn · dinlen: hedefe varınca bekleme (sn) · yari: gövde+yüzgeç yarı yüksekliği (yüzeye ve zemine değmesin) · taban: dip balığının zeminden yüksekliği
const BALIK_MODEL = {
  betta: { dosya: 'balik-beta', ton: [0, 128], olcek: 0.8, kuyruk: 0.075, yuzgec: 0.55, parlaklik: 0.34, vurus: 3.4, hiz: 2, dinlen: [1.5, 3], salin: 1.7, donme: 1.1 },
  neon: { dosya: 'balik-neon', ton: [0], olcek: 1.05, kuyruk: 0.075, yuzgec: 0.12, parlaklik: 0.3, vurus: 13 },
  lepistes: { dosya: 'balik-lepistes', ton: [0, -34, 172], olcek: 1.12, kuyruk: 0.1, yuzgec: 0.26, parlaklik: 0.3, vurus: 9 },
  koridoras: { dosya: 'balik-koridoras', ton: [0], olcek: 1.05, kuyruk: 0.07, yuzgec: 0.12, parlaklik: 0.08, vurus: 8, dip: true, taban: 0.75, hiz: 2.2, zipla: true },
  japon: { dosya: 'balik-japon', ton: [0, 0, 9], olcek: 1, kuyruk: 0.085, yuzgec: 0.34, parlaklik: 0.2, vurus: 4.6, hiz: 2.6, dinlen: [0.5, 2], salin: 2, donme: 1.2, yari: 3.4 },
  melek: { dosya: 'balik-melek', ton: [0], olcek: 0.95, kuyruk: 0.05, yuzgec: 0.2, parlaklik: 0.24, vurus: 3.6, hiz: 1.8, dinlen: [1.5, 4], salin: 1.5, donme: 1, yari: 6 },
  kilic: { dosya: 'balik-kilic', ton: [0, 0, 16], olcek: 1, kuyruk: 0.07, yuzgec: 0.14, parlaklik: 0.24, vurus: 8, hiz: 4 },
  prenses: { dosya: 'balik-prenses', ton: [0], olcek: 1, kuyruk: 0.07, yuzgec: 0.1, parlaklik: 0.17, vurus: 6.5, hiz: 3.4, dinlen: [0.5, 2.5] },
  vatoz: { dosya: 'balik-vatoz', ton: [0], olcek: 0.95, kuyruk: 0.05, yuzgec: 0.08, parlaklik: 0.08, vurus: 6, dip: true, taban: 0.5, hiz: 3, dinlen: [5, 16] },
};

function balikModeliIsle(gltf) {
  const parcalar = [];
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o => { if (o.isMesh) parcalar.push({ geo: duzGeometri(o), mat: o.material, yuzgec: o.name.startsWith('yuzgec') }); });
  const govde = parcalar.find(p => !p.yuzgec).geo.boundingBox;
  return { parcalar, boy: govde.max.x - govde.min.x };
}

// Gövde dalgası kuyruğa doğru büyür; yüzgeçler esneklik değerine (esnek.x: 0 dip, 1 uç) göre ayrıca salınır
const BALIK_VERT = `
uniform float uVurus; uniform float uSalin; uniform float uGuc; uniform float uDonus; uniform float uBoy; uniform float uKuyruk; uniform float uYuzgec;
attribute vec2 esnek;
float tkGovde(float x) {
  float s = clamp(0.5 - x / uBoy, 0.0, 2.6);
  float e = s * s / (0.55 + s);
  return uBoy * e * (uKuyruk * uGuc * sin(uVurus - s * 3.4) + uDonus * 0.16 * s);
}`;
const BALIK_SEKIL = `
{
  float tkE = esnek.x * esnek.x;
  transformed.z += tkGovde(position.x) + tkE * uYuzgec * (sin(uSalin - esnek.y * 7.0 - esnek.x * 2.4) + 0.45 * sin(uSalin * 1.7 + esnek.y * 13.0));
  transformed.y += tkE * uYuzgec * 0.35 * sin(uSalin * 0.8 + esnek.y * 5.0);
  transformed.x += tkE * uYuzgec * 0.25 * cos(uSalin * 0.7 + esnek.y * 4.0);
}`;
const BALIK_RENK_GLSL = `
uniform float uTon;
vec3 tkRenk(vec3 c) {
  if (uTon != 0.0) {
    const vec3 k = vec3(0.57735);
    float cs = cos(uTon), sn = sin(uTon);
    c = max(c * cs + cross(k, c) * sn + k * dot(k, c) * (1.0 - cs), 0.0);
  }
  float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
  return max(mix(vec3(l), c, 1.22), 0.0);
}`;

function balikMalzemesi(kaynak, yuzgec, B, hareket) {
  const m = kaynak.clone();
  m.envMapIntensity = yuzgec ? 0.6 : 1.5;
  m.emissive = new THREE.Color(1, 1, 1);
  m.emissiveMap = m.map;                   // yüzgeçten geçen ışık ve pulların canlılığı
  m.emissiveIntensity = yuzgec ? B.parlaklik : B.parlaklik * 0.6;
  if (yuzgec) { m.depthWrite = false; m.side = THREE.DoubleSide; m.roughness = 0.45; }
  underwater(m, { caustics: true });
  const su = m.onBeforeCompile;
  m.onBeforeCompile = sh => {
    su(sh);
    Object.assign(sh.uniforms, hareket);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', `#include <common>${BALIK_VERT}`)
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
float tkEgim = (tkGovde(position.x + 0.05) - tkGovde(position.x - 0.05)) * 10.0;
objectNormal = normalize(vec3(objectNormal.x - tkEgim * objectNormal.z, objectNormal.y, objectNormal.z));`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>${BALIK_SEKIL}`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>${BALIK_RENK_GLSL}`)
      .replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb = tkRenk(diffuseColor.rgb);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance = tkRenk(totalEmissiveRadiance);');
  };
  m.customProgramCacheKey = () => 'tk-balik';
  return m;
}

// Tek bir balık; model henüz inmediyse null
function buildFishModel(id, r) {
  const B = BALIK_MODEL[id], M = hazirModel.get(B.dosya);
  if (!M) return null;
  const outer = new THREE.Group(), inner = new THREE.Group(), olcek = B.olcek * (0.88 + r() * 0.2);
  inner.rotation.y = -Math.PI / 2; // model +x'e bakıyor; lookAt +z kullandığı için çevir
  inner.scale.setScalar(olcek);
  outer.add(inner);
  const hareket = { uVurus: { value: 0 }, uSalin: { value: r() * 20 }, uGuc: { value: 1 }, uDonus: { value: 0 }, uBoy: { value: M.boy }, uKuyruk: { value: B.kuyruk }, uYuzgec: { value: B.yuzgec }, uTon: { value: DER(B.ton[Math.floor(r() * B.ton.length)]) } };
  M.parcalar.forEach(p => {
    const m = new THREE.Mesh(p.geo, balikMalzemesi(p.mat, p.yuzgec, B, hareket));
    m.castShadow = !p.yuzgec || ['betta', 'japon', 'melek'].includes(id);
    m.receiveShadow = !p.yuzgec;
    // arka camdaki buğu katmanı (renderOrder 1) saydam yüzgeçlerin üstüne boyanmasın:
    // balıklar ondan sonra, su yüzeyi ve camdan önce çizilir
    m.renderOrder = p.yuzgec ? 2.1 : 2;
    m.frustumCulled = false; // gölgelendirici köşeleri oynatıyor
    inner.add(m);
  });
  outer.userData = { inner, hareket, vurus: B.vurus, B, dip: !!B.dip, taban: B.taban || 0, yari: (B.yari || 1.6) * olcek / B.olcek, len: M.boy * olcek * 1.35 };
  return outer;
}

/* ---------- Arka cam fonu ---------- */
// Sayfa bu listeyi seçici olarak gösterir. renk: seçicideki küçük örnek.
export const FONLAR = [
  { id: 'yok', ad: 'Fon yok', renk: 'transparent' },
  { id: 'buzlu', ad: 'Buzlu folyo', renk: 'linear-gradient(#f4faf9,#c4dedc)' },
  { id: 'siyah', ad: 'Siyah', renk: '#141414' },
  { id: 'beyaz', ad: 'Beyaz', renk: '#f6f5f0' },
  { id: 'mavi', ad: 'Mavi', renk: 'linear-gradient(#6fb3e8,#0d3f7a)' },
  { id: 'sualti', ad: 'Su altı', renk: 'linear-gradient(#3fa3b8,#0b2f45)' },
  { id: 'yesil', ad: 'Koyu yeşil', renk: 'linear-gradient(#2f5a3a,#0f2416)' },
];

const fonCache = new Map();
function fonDokusu(id) {
  if (fonCache.has(id)) return fonCache.get(id);
  let t = null;
  const dikey = (stops) => canvasTexture(8, 512, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h);
    stops.forEach(([o, c]) => g.addColorStop(o, c));
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  }, { repeat: false });
  if (id === 'buzlu') t = canvasTexture(256, 256, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, '#f3fbf9'); g.addColorStop(0.45, '#cfe3df'); g.addColorStop(1, '#8fb0ac');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    const o = x.createRadialGradient(w / 2, h * 0.1, 10, w / 2, h * 0.2, w * 0.75); // lambanın filmdeki ışığı
    o.addColorStop(0, 'rgba(255,255,255,.5)'); o.addColorStop(1, 'rgba(90,130,128,.16)');
    x.fillStyle = o; x.fillRect(0, 0, w, h);
  }, { repeat: false });
  else if (id === 'mavi') t = dikey([[0, '#7cbcec'], [0.55, '#2f78bf'], [1, '#0c3a72']]);
  else if (id === 'yesil') t = dikey([[0, '#35613f'], [1, '#0e2215']]);
  else if (id === 'sualti') t = canvasTexture(1024, 768, (x, w, h) => {
    const r = rng(7);
    // derinlik: üstte turkuaz, altta koyu lacivert
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, '#5cc2cf'); g.addColorStop(0.35, '#2a8aa3'); g.addColorStop(0.75, '#124e6b'); g.addColorStop(1, '#0a2a3d');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    // yüzeyden süzülen ışık hüzmeleri
    x.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 9; i++) {
      const cx = r() * w, gen = 40 + r() * 90, egim = (r() - 0.5) * 220;
      const lg = x.createLinearGradient(0, 0, 0, h * 0.9);
      lg.addColorStop(0, 'rgba(220,255,250,.22)'); lg.addColorStop(1, 'rgba(220,255,250,0)');
      x.fillStyle = lg;
      x.beginPath(); x.moveTo(cx - gen / 4, 0); x.lineTo(cx + gen / 4, 0);
      x.lineTo(cx + egim + gen, h * 0.9); x.lineTo(cx + egim - gen, h * 0.9); x.closePath(); x.fill();
    }
    x.globalCompositeOperation = 'source-over';
    // uzakta, sise karışan kaya ve bitki siluetleri
    const siluet = (renk, taban, yuk, adet) => {
      x.fillStyle = renk;
      for (let i = 0; i < adet; i++) {
        const cx = r() * w, en = 60 + r() * 160, boy = yuk * (0.5 + r() * 0.8);
        x.beginPath(); x.ellipse(cx, taban, en, boy, 0, Math.PI, 0); x.fill();
      }
      for (let i = 0; i < adet * 3; i++) {   // ince su bitkileri
        const cx = r() * w, boy = yuk * (1.2 + r() * 1.8);
        x.strokeStyle = renk; x.lineWidth = 3 + r() * 5; x.lineCap = 'round';
        x.beginPath(); x.moveTo(cx, taban);
        x.bezierCurveTo(cx + (r() - 0.5) * 60, taban - boy * 0.4, cx + (r() - 0.5) * 80, taban - boy * 0.7, cx + (r() - 0.5) * 50, taban - boy);
        x.stroke();
      }
    };
    siluet('rgba(18,70,92,.55)', h, h * 0.22, 6);
    siluet('rgba(8,40,56,.8)', h, h * 0.14, 5);
    // süzülen partiküller
    for (let i = 0; i < 160; i++) {
      x.fillStyle = `rgba(230,255,250,${0.08 + r() * 0.25})`;
      x.beginPath(); x.arc(r() * w, r() * h * 0.85, 0.6 + r() * 2.2, 0, Math.PI * 2); x.fill();
    }
  }, { repeat: false });
  fonCache.set(id, t);
  return t;
}

// Arka camın hemen içine fon yerleştirir. 'yok' ise hiçbir şey eklemez.
function buildFon(g, id, I) {
  if (!id || id === 'yok') return;
  const yuk = Math.max(I.H, I.waterTop) - I.y0 + 0.5;
  let mat;
  if (id === 'buzlu') {
    mat = new THREE.MeshBasicMaterial({ map: fonDokusu(id), transparent: true, opacity: 0.8, depthWrite: false });
  } else if (id === 'siyah' || id === 'beyaz') {
    mat = new THREE.MeshStandardMaterial({ color: id === 'siyah' ? '#121212' : '#f3f2ec', roughness: 0.85, metalness: 0 });
  } else {
    // renkli fonlar ışıktan bağımsız, baskı film gibi tam renkli görünsün
    mat = new THREE.MeshBasicMaterial({ map: fonDokusu(id), toneMapped: false });
  }
  const fon = new THREE.Mesh(new THREE.PlaneGeometry(I.L - 0.1, yuk), mat);
  fon.position.set(0, I.y0 + yuk / 2 - 0.25, -I.W / 2 + 0.1);
  fon.renderOrder = id === 'buzlu' ? 1 : 0;
  fon.userData.noAO = true;
  g.add(fon);
}

/* ---------- Ortam: arka plan, kaide, lamba ---------- */

function backgroundTexture() {
  return canvasTexture(16, 512, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, '#f7f6f0'); g.addColorStop(0.55, '#eceee4'); g.addColorStop(1, '#d9dccd');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  }, { repeat: false });
}

let woodTopTex = null;
// Kaide: dikişsiz ahşap damarı (renk + kabartma)
function woodTexture() {
  if (woodTopTex) return woodTopTex;
  const w = 1024, h = 256, r = rng(12), yuk = document.createElement('canvas');
  yuk.width = w; yuk.height = h;
  const y = yuk.getContext('2d');
  y.fillStyle = '#808080'; y.fillRect(0, 0, w, h);
  const map = canvasTexture(w, h, x => {
    x.fillStyle = '#a3744a'; x.fillRect(0, 0, w, h);
    const cizgi = (y0, a, k1, k2, f, kalin, renk, koyu) => [[x, renk], [y, koyu]].forEach(([c, s]) => {
      c.strokeStyle = s; c.lineWidth = kalin;
      for (const o of [0, h, -h]) { c.beginPath(); for (let px = 0; px <= w; px += 16) { const q = px / w * Math.PI * 2; c.lineTo(px, y0 + o + Math.sin(q * k1 + f) * a + Math.sin(q * k2 + f * 2) * a * 0.35); } c.stroke(); }
    });
    for (let i = 0; i < 26; i++) cizgi(r() * h, 5 + r() * 8, 1, 3, r() * 6, 8 + r() * 22, `rgba(${r() > 0.5 ? '96,58,30' : '205,160,112'},${0.06 + r() * 0.1})`, 'rgba(128,128,128,0)');
    for (let i = 0; i < 150; i++) { const g = 0.12 + r() * 0.24; cizgi(r() * h, 4 + r() * 7, 1 + (r() > 0.6 ? 1 : 0), 4, r() * 6, 0.6 + r() * 1.6, `rgba(${r() > 0.35 ? '74,42,20' : '214,172,124'},${g})`, `rgba(50,50,50,${g})`); }
    for (let i = 0; i < 1600; i++) { const px = r() * w, py = r() * h, b = 4 + r() * 16; x.fillStyle = 'rgba(56,30,14,.28)'; x.fillRect(px, py, b, 0.9); y.fillStyle = 'rgba(20,20,20,.5)'; y.fillRect(px, py, b, 1); }
  });
  woodTopTex = { map, normal: normalFromCanvas(yuk, 1.1) };
  return woodTopTex;
}

// Tankled alüminyum aydınlatma barı (6500K)
function buildLampBar(L, W, H) {
  const g = new THREE.Group();
  const alu = new THREE.MeshStandardMaterial({ color: '#c8ccce', metalness: 1, roughness: 0.32 });
  const len = L * 0.92, y = H + 7;
  const bar = new THREE.Mesh(new THREE.BoxGeometry(len, 1.1, 5), alu);
  bar.position.y = y;
  bar.castShadow = false; // ışığın kaynağı olduğu için zemine gölge düşürmesin
  g.add(bar);
  const led = new THREE.Mesh(new THREE.PlaneGeometry(len - 2, 3.2), new THREE.MeshStandardMaterial({ color: '#ffffff', emissive: '#f2f6ff', emissiveIntensity: 3.2 }));
  led.rotation.x = Math.PI / 2;
  led.position.y = y - 0.56;
  g.add(led);
  for (const s of [-1, 1]) {
    const leg = new THREE.Mesh(new THREE.BoxGeometry(0.5, 7.4, 1.2), alu);
    leg.position.set(s * (len / 2 - 2), H + 3.3, -W / 2 + 0.6);
    g.add(leg);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.5, W / 2 + 0.2), alu);
    arm.position.set(s * (len / 2 - 2), y - 0.2, -W / 4 + 0.3);
    g.add(arm);
  }
  return g;
}

/* ---------- Sahne ---------- */

export function createAquarium(container, { onModelError, onQuality } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping; // renkleri soldurmaz (balık ve ürün renkleri gerçeğine yakın kalır)
  renderer.toneMappingExposure = 0.88;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  container.appendChild(renderer.domElement);
  RectAreaLightUniformsLib.init();

  const scene = new THREE.Scene();
  scene.background = backgroundTexture();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.45;

  const camera = new THREE.PerspectiveCamera(35, 1, 0.5, 5000);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.autoRotate = true;
  controls.autoRotateSpeed = 0.7;
  controls.maxPolarAngle = THREE.MathUtils.degToRad(92);
  controls.enablePan = false;

  scene.add(new THREE.HemisphereLight('#ffffff', '#b8a98a', 0.35));
  const sun = new THREE.DirectionalLight('#f4f7ff', 1.3);
  sun.castShadow = true;
  sun.shadow.bias = -0.0004;
  sun.shadow.normalBias = 0.04;
  scene.add(sun, sun.target);
  const fill = new THREE.DirectionalLight('#fff4e6', 0.35);
  fill.position.set(-80, 40, 120);
  scene.add(fill);
  const area = new THREE.RectAreaLight('#f3f6ff', 6, 10, 4);
  scene.add(area);

  // Zemin: yumuşak temas gölgesi + gölge alan düzlem
  const shadowTex = canvasTexture(128, 128, (x) => {
    const gr = x.createRadialGradient(64, 64, 4, 64, 64, 64);
    gr.addColorStop(0, 'rgba(40,50,35,.32)'); gr.addColorStop(1, 'rgba(40,50,35,0)');
    x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  }, { repeat: false, srgb: false });
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false }));
  contact.rotation.x = -Math.PI / 2;
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShadowMaterial({ opacity: 0.14 }));
  floor.rotation.x = -Math.PI / 2;
  floor.receiveShadow = true;
  scene.add(contact, floor);

  const root = new THREE.Group();
  scene.add(root);
  let tankGroup = null, contentGroup = null;
  let waterSurface = null, particles = null;

  const state = {
    model: { tip: 'kutu', L: 60, W: 30, H: 36, cam: 0.6 },
    interior: null, // { L, W, H, y0, waterTop }
    zemin: 'aquasoil', kalinlik: 5,
    plants: [], hardscape: [], fish: [], seed: 1, fon: 'buzlu',
    quality: 'yuksek',
  };

  /* --- Post-processing --- */
  let composer = null, bloom = null;
  function buildComposer() {
    const w = Math.max(1, container.clientWidth), h = Math.max(1, container.clientHeight);
    const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4 });
    composer = new EffectComposer(renderer, rt);
    composer.addPass(new RenderPass(scene, camera));
    // Not: ortam gölgesi (GTAO) zemin kesitinde çizgi/şerit izleri bıraktığı için kullanılmıyor
    bloom = new UnrealBloomPass(new THREE.Vector2(w, h), 0.35, 0.5, 1.1); // yalnızca lamba gibi parlak (HDR) kaynaklar parlasın
    composer.addPass(bloom);
    composer.addPass(new OutputPass());
  }

  function applyQuality() {
    const hi = state.quality === 'yuksek';
    // 4x kenar yumuşatma açık olduğu için ~3 milyon piksel yeterli; büyük ekranlarda kare hızını korur
    renderer.setPixelRatio(hi ? Math.max(1, Math.min(window.devicePixelRatio, 2, Math.sqrt(3e6 / Math.max(1, container.clientWidth * container.clientHeight)))) : 1);
    sun.shadow.mapSize.set(hi ? 2048 : 1024, hi ? 2048 : 1024);
    if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; }
    if (hi && !composer) buildComposer();
    resize();
  }

  /* --- Zemin yüksekliği --- */
  function surfaceY(x, z) {
    const I = state.interior;
    if (!I || state.zemin === 'yok' || !ZEMIN_GORUNUM[state.zemin]) return I ? I.y0 : 0;
    const back = clamp((I.W / 2 - z) / I.W, 0, 1); // 0 ön, 1 arka
    const t = state.kalinlik;
    // düzensiz, yumuşak dalgalanma (düzenli sinüs çizgileri yerine)
    const bumps = fbm(x * 0.03 + state.seed * 3.1, z * 0.045, state.seed * 0.37, 2) * 0.6;
    return I.y0 + t * (0.85 + 0.75 * back * back) + bumps * Math.min(1, t / 4);
  }

  /* --- Akvaryum gövdesi --- */
  // Cam: içeriği örtmez, yalnızca odanın (pencere, tavan ışığı) yansımasını açıya göre ekler
  const glassMat = new THREE.ShaderMaterial({
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false,
    vertexShader: `varying vec3 vN; varying vec3 vP;
void main() { vec4 w = modelMatrix * vec4(position, 1.0); vP = w.xyz; vN = mat3(modelMatrix) * normal; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `varying vec3 vN; varying vec3 vP;
float pencere(vec2 a, vec2 m, vec2 b, float y) { vec2 d = abs(a - m) - b; return (1.0 - smoothstep(-y, y, d.x)) * (1.0 - smoothstep(-y, y, d.y)); }
void main() {
  vec3 N = normalize(vN), V = normalize(cameraPosition - vP), R = reflect(-V, N);
  float F = min(0.035 + 0.965 * pow(1.0 - abs(dot(N, V)), 5.0), 0.15); // sıyırma açısında yan cam bembeyaz olmasın
  vec2 a = vec2(atan(R.x, R.z), asin(clamp(R.y, -1.0, 1.0)));
  float isik = 0.16 + 0.22 * smoothstep(-0.4, 0.9, a.y);
  float p = pencere(a, vec2(-0.72, 0.22), vec2(0.24, 0.42), 0.03);
  p *= 1.0 - 0.55 * pencere(a, vec2(-0.72, 0.22), vec2(0.012, 1.0), 0.008);
  isik += 1.9 * p + 0.8 * pencere(a, vec2(1.25, 0.3), vec2(0.3, 0.5), 0.12);
  gl_FragColor = vec4(vec3(0.95, 1.0, 0.98) * isik * F, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`,
  });
  const glassEdgeMat = new THREE.MeshPhysicalMaterial({ color: '#86c4b0', transparent: true, opacity: 0.6, roughness: 0.05, clearcoat: 1, depthWrite: false });
  const siliconeMat = new THREE.MeshStandardMaterial({ color: '#1e2422', roughness: 0.4, transparent: true, opacity: 0.8 });

  function buildBoxTank() {
    const { L, W, H, cam } = state.model;
    const g = new THREE.Group();
    const panes = [
      [L, cam, W, 0, cam / 2, 0],               // taban
      [L, H, cam, 0, H / 2, W / 2 - cam / 2],   // ön
      [L, H, cam, 0, H / 2, -W / 2 + cam / 2],  // arka
      [cam, H, W - cam * 2, L / 2 - cam / 2, H / 2, 0],
      [cam, H, W - cam * 2, -L / 2 + cam / 2, H / 2, 0],
    ];
    panes.forEach(([sx, sy, sz, x, y, z]) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), glassMat);
      m.position.set(x, y, z);
      m.renderOrder = 5;
      m.userData.noAO = true;
      g.add(m);
    });
    // Camın kenarları (gerçek camda yeşilimsi görünür) ve siyah silikon
    const e = cam * 1.02;
    const edges = [
      ...[[1, 1], [1, -1], [-1, 1], [-1, -1]].map(([sx, sz]) => [e, H, e, sx * (L / 2 - e / 2), H / 2, sz * (W / 2 - e / 2)]),
      [L, e, e, 0, H - e / 2, W / 2 - e / 2], [L, e, e, 0, H - e / 2, -W / 2 + e / 2],
      [e, e, W, L / 2 - e / 2, H - e / 2, 0], [e, e, W, -L / 2 + e / 2, H - e / 2, 0],
    ];
    edges.forEach(([sx, sy, sz, x, y, z]) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), glassEdgeMat);
      m.position.set(x, y, z);
      m.renderOrder = 6;
      m.userData.noAO = true;
      g.add(m);
    });
    const s = 0.35;
    [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(([sx, sz]) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(s, H - cam, s), siliconeMat);
      m.position.set(sx * (L / 2 - cam - s / 2), cam + (H - cam) / 2, sz * (W / 2 - cam - s / 2));
      m.userData.noAO = true;
      g.add(m);
    });
    // Ahşap kaide
    const wood = woodTexture(), kutu = new THREE.BoxGeometry(L + 8, 4, W + 8), kuv = kutu.attributes.uv, kp = kutu.attributes.position, kn = kutu.attributes.normal;
    for (let i = 0; i < kuv.count; i++) { // damar ölçüsü her yüzde aynı kalsın
      const yan = Math.abs(kn.getX(i)) > 0.5;
      kuv.setXY(i, (yan ? kp.getZ(i) : kp.getX(i)) / 48 + 0.13, (Math.abs(kn.getY(i)) > 0.5 ? kp.getZ(i) : kp.getY(i)) / 14 + (yan ? 0.4 : 0));
    }
    const plinth = new THREE.Mesh(kutu, new THREE.MeshStandardMaterial({ map: wood.map, normalMap: wood.normal, normalScale: new THREE.Vector2(0.5, 0.5), roughness: 0.5, metalness: 0 }));
    plinth.position.y = -2;
    plinth.receiveShadow = plinth.castShadow = true;
    g.add(plinth);
    g.add(buildLampBar(L, W, H));
    state.interior = { L: L - cam * 2, W: W - cam * 2, H: H - cam, y0: cam, waterTop: H - 2, floorY: -4 };
    return g;
  }

  const loader = new GLTFLoader();
  const modelCache = new Map();
  async function buildCustomTank(cfg) {
    let gltf = modelCache.get(cfg.dosya);
    if (!gltf) {
      gltf = await loader.loadAsync(cfg.dosya);
      modelCache.set(cfg.dosya, gltf);
    }
    const g = new THREE.Group();
    const model = gltf.scene.clone(true);
    model.scale.setScalar(cfg.olcek ?? 100);
    const box = new THREE.Box3().setFromObject(model);
    const c = box.getCenter(new THREE.Vector3());
    model.position.set(-c.x, -box.min.y, -c.z);
    model.traverse(o => {
      if (!o.isMesh) return;
      o.castShadow = o.receiveShadow = true;
      if (o.material?.transparent) o.userData.noAO = true;
    });
    g.add(model);
    const ic = cfg.ic;
    const y0 = cfg.icTaban ?? 0;
    state.interior = { L: ic.L, W: ic.W, H: ic.H, y0, waterTop: y0 + (cfg.su ?? ic.H - 2), floorY: 0 };
    if (cfg.camEkle) {
      const glass = new THREE.Mesh(new THREE.BoxGeometry(ic.L, ic.H, ic.W), glassMat);
      glass.position.y = y0 + ic.H / 2;
      glass.renderOrder = 5;
      glass.userData.noAO = true;
      g.add(glass);
    }
    return g;
  }

  /* --- İçerik: zemin, taş/kök, bitkiler, su --- */
  function substrateMaterial(key, { side = false } = {}) {
    const { map, normal } = grainTextures(key);
    const m = side
      // Cam arkasından görünen kesit: sıkışmış/ıslak, biraz daha koyu; normal haritası yok (çizgi oluşmasın)
      ? new THREE.MeshStandardMaterial({ map, color: '#cfc7bd', roughness: 1, metalness: 0, side: THREE.DoubleSide })
      : new THREE.MeshStandardMaterial({ map, normalMap: normal, normalScale: new THREE.Vector2(0.6, 0.6), roughness: 0.95, metalness: 0, vertexColors: true });
    return underwater(m, { caustics: !side });
  }

  let zeminUst = null;
  // Taş, kök ve bitki diplerinde zemini koyulaştırır (temas gölgesi)
  function zeminGolgesi(noktalar) {
    if (!zeminUst) return;
    const p = zeminUst.geometry.attributes.position, c = zeminUst.geometry.attributes.color, k = new Float32Array(p.count);
    const yakin = noktalar.filter(q => q.y - surfaceY(q.x, q.z) < 3);
    for (let i = 0; i < p.count; i++) {
      let t = 0;
      for (const q of yakin) { const dx = p.getX(i) - q.x, dz = p.getZ(i) - q.z, R = q.r || 2.6, u = (dx * dx + dz * dz) / (R * R); if (u < 4) t += (q.g || 0.34) * Math.exp(-u * 1.6); }
      k[i] = 1 - Math.min(0.68, t);
      c.setXYZ(i, k[i], k[i], k[i]);
    }
    c.needsUpdate = true;
  }

  function buildSubstrate(g) {
    zeminUst = null;
    const I = state.interior, look = ZEMIN_GORUNUM[state.zemin];
    if (!look) return;
    const nx = 110, nz = 56;
    const top = new THREE.PlaneGeometry(I.L, I.W, nx, nz);
    top.rotateX(-Math.PI / 2);
    const pos = top.attributes.position;
    for (let i = 0; i < pos.count; i++) pos.setY(i, surfaceY(pos.getX(i), pos.getZ(i)));
    top.computeVertexNormals();
    const uv = top.attributes.uv;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) / TILE_CM, pos.getZ(i) / TILE_CM);
    top.setAttribute('color', new THREE.BufferAttribute(new Float32Array(pos.count * 3).fill(1), 3));
    const topMesh = zeminUst = new THREE.Mesh(top, substrateMaterial(state.zemin));
    topMesh.receiveShadow = true;
    g.add(topMesh);

    // Yan yüzler: cam arkasından görünen zemin kesiti
    const sides = [];
    const edge = (x0, z0, x1, z1, n) => {
      const pts = [];
      for (let i = 0; i <= n; i++) {
        const x = lerp(x0, x1, i / n), z = lerp(z0, z1, i / n);
        pts.push([x, z, surfaceY(x, z)]);
      }
      sides.push(pts);
    };
    edge(-I.L / 2, I.W / 2, I.L / 2, I.W / 2, nx);
    edge(I.L / 2, -I.W / 2, -I.L / 2, -I.W / 2, nx);
    edge(I.L / 2, I.W / 2, I.L / 2, -I.W / 2, nz);
    edge(-I.L / 2, -I.W / 2, -I.L / 2, I.W / 2, nz);
    const altY = look.alt ? I.y0 + state.kalinlik * 0.45 : null;
    const layer = (key, yFrom, yTo) => {
      const verts = [], uvs = [], idx = [];
      sides.forEach(pts => {
        const start = verts.length / 3;
        let run = 0;
        pts.forEach(([x, z, y], i) => {
          if (i) run += Math.hypot(x - pts[i - 1][0], z - pts[i - 1][1]);
          const yb = yFrom, yt = yTo === null ? y : Math.min(y, yTo);
          verts.push(x, yb, z, x, yt, z);
          uvs.push(run / TILE_CM, yb / TILE_CM, run / TILE_CM, yt / TILE_CM);
        });
        for (let i = 0; i < pts.length - 1; i++) {
          const a = start + i * 2;
          idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3);
        }
      });
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', new THREE.Float32BufferAttribute(verts, 3));
      geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
      geo.setIndex(idx);
      geo.computeVertexNormals();
      const sideMesh = new THREE.Mesh(geo, substrateMaterial(key, { side: true }));
      sideMesh.userData.noAO = true;
      g.add(sideMesh);
    };
    if (look.alt) {
      layer(look.alt, I.y0, altY);
      layer(state.zemin, altY, null);
    } else {
      layer(state.zemin, I.y0, null);
    }

    // Yüzeyde gerçek taneler: ön cama yakın yerde daha sık (yakından bakınca zemin düz görünmesin)
    if (!look.tas) {
      const r = rng(state.seed * 5 + 1), iri = clamp(look.mm / 10, 0.1, 0.32), n = Math.min(5200, Math.round(I.L * I.W * (look.mm > 2 ? 3.2 : 1.6)));
      const geo = new THREE.IcosahedronGeometry(0.5, 0), mats = [], renkler = [];
      for (let i = 0; i < n; i++) {
        const s = iri * (0.75 + r() * 0.7), x = (r() - 0.5) * (I.L - 0.4), z = I.W / 2 - 0.2 - Math.pow(r(), 1.5) * (I.W - 0.4);
        mats.push(mat4(x, surfaceY(x, z) + s * 0.12, z, r() * 6, r() * 6, r() * 6, s, s * (0.65 + r() * 0.3), s * (0.8 + r() * 0.3)));
        renkler.push(new THREE.Color(look.palette[Math.floor(r() * look.palette.length)]));
      }
      const m = instanced(geo, underwater(new THREE.MeshStandardMaterial({ roughness: 0.95 }), { caustics: true }), mats, 0.3, r, renkler);
      m.castShadow = false;
      g.add(m);
    }

    // İri zeminler: üzerine gerçek taş taneleri
    if (look.tas) {
      const r = rng(state.seed * 7 + 3);
      const avg = (look.tas[0] + look.tas[1]) / 2;
      const count = Math.min(6000, Math.round((I.L * I.W) / (avg * avg) * 0.6));
      const geo = new THREE.IcosahedronGeometry(1, 1);
      const p = geo.attributes.position;
      for (let i = 0; i < p.count; i++) { const k = 0.85 + ((i * 7919) % 13) / 60; p.setXYZ(i, p.getX(i) * k, p.getY(i) * k, p.getZ(i) * k); }
      geo.computeVertexNormals();
      const mats = [];
      for (let i = 0; i < count; i++) {
        const s = between(r, look.tas) / 2;
        const x = (r() - 0.5) * (I.L - s * 2), z = (r() - 0.5) * (I.W - s * 2);
        mats.push(mat4(x, surfaceY(x, z) - s * 0.15, z, r() * 3, r() * 3, r() * 3, s * (0.8 + r() * 0.5), s * (0.5 + r() * 0.3), s * (0.8 + r() * 0.5)));
      }
      const mesh = new THREE.InstancedMesh(geo, underwater(new THREE.MeshStandardMaterial({ roughness: 0.9 }), { caustics: true }), mats.length);
      const col = new THREE.Color();
      mats.forEach((m, i) => {
        mesh.setMatrixAt(i, m);
        mesh.setColorAt(i, col.set(look.tasRenk[Math.floor(r() * look.tasRenk.length)]));
      });
      mesh.castShadow = mesh.receiveShadow = true;
      g.add(mesh);
    }
  }

  function buildWater(g) {
    const I = state.interior;
    const h = I.waterTop - I.y0;
    // Arka cam fonu (seçilebilir: yok, buzlu folyo, siyah, beyaz, mavi, su altı, yeşil)
    buildFon(g, state.fon, I);
    // Su yüzeyi: hareketli dalgacıklar ve yansıma
    if (!buildWater.normal) {
      const hc = document.createElement('canvas');
      hc.width = hc.height = 256;
      const x = hc.getContext('2d'), img = x.createImageData(256, 256);
      for (let yy = 0; yy < 256; yy++) for (let xx = 0; xx < 256; xx++) {
        const u = xx / 256 * Math.PI * 2, v = yy / 256 * Math.PI * 2;
        const hv = Math.sin(u * 3 + Math.sin(v * 2) * 1.5) * 0.4 + Math.sin(v * 5 + u) * 0.3 + Math.sin((u + v) * 7) * 0.15 + Math.sin((u - v) * 4) * 0.2;
        const k = (hv * 0.5 + 0.5) * 255, i = (yy * 256 + xx) * 4;
        img.data[i] = img.data[i + 1] = img.data[i + 2] = k; img.data[i + 3] = 255;
      }
      x.putImageData(img, 0, 0);
      buildWater.normal = normalFromCanvas(hc, 4);
    }
    const nm = buildWater.normal;
    nm.repeat.set(I.L / 25, I.W / 25);
    waterSurface = new THREE.Mesh(new THREE.PlaneGeometry(I.L - 0.1, I.W - 0.1),
      new THREE.MeshStandardMaterial({ color: '#000000', roughness: 0.04, metalness: 0, normalMap: nm, normalScale: new THREE.Vector2(0.35, 0.35), envMapIntensity: 0.9, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    waterSurface.rotation.x = -Math.PI / 2;
    waterSurface.position.y = I.waterTop;
    waterSurface.renderOrder = 3;
    waterSurface.userData.noAO = true;
    g.add(waterSurface);
    // Suyun cama değdiği ince parlak çizgi
    const cizgi = new THREE.MeshBasicMaterial({ color: '#dff3ee', transparent: true, opacity: 0.5, depthWrite: false });
    [[I.L, 0.05, 0, I.W / 2 - 0.05], [I.L, 0.05, 0, -I.W / 2 + 0.05], [0.05, I.W, I.L / 2 - 0.05, 0], [0.05, I.W, -I.L / 2 + 0.05, 0]].forEach(([a, b, x, z]) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(a, 0.16, b), cizgi);
      m.position.set(x, I.waterTop + 0.02, z); m.renderOrder = 4;
      g.add(m);
    });
    // Suda süzülen ince partiküller
    const n = Math.min(400, Math.round(I.L * I.W * h / 180));
    const pp = new Float32Array(n * 3);
    const r = rng(99);
    for (let i = 0; i < n; i++) { pp[i * 3] = (r() - 0.5) * (I.L - 2); pp[i * 3 + 1] = I.y0 + r() * h; pp[i * 3 + 2] = (r() - 0.5) * (I.W - 2); }
    const pg = new THREE.BufferGeometry();
    pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
    particles = new THREE.Points(pg, new THREE.PointsMaterial({ color: '#ffffff', size: 0.1, transparent: true, opacity: 0.2, depthWrite: false }));
    particles.userData = { noAO: true, bounds: { L: I.L - 2, W: I.W - 2, y0: I.y0, h } };
    g.add(particles);
  }

  // Yerleştirme: çakışmayı azaltmak için en boş noktayı seç
  function spotPicker(r) {
    const I = state.interior, placed = [];
    const pick = (zr, radius) => {
      let best = null, bestD = -Infinity;
      for (let t = 0; t < 24; t++) {
        const x = (r() - 0.5) * Math.max(0, I.L - radius * 2 - 3);
        const z = clamp(I.W / 2 - between(r, zr) * I.W, -I.W / 2 + radius + 1, I.W / 2 - radius - 1);
        const d = placed.reduce((m, p) => Math.min(m, Math.hypot(p.x - x, p.z - z) - p.r - radius), 999);
        if (d > bestD) { bestD = d; best = { x, z }; }
      }
      placed.push({ ...best, r: radius });
      return best;
    };
    return pick;
  }

  // Taş, kök ve dekor ürünleri. Döner: epifitlerin tutunacağı noktalar [{ p, n, ornek }]
  function buildHardscape(g, pick, r) {
    const I = state.interior, anchors = [], su = I.waterTop - I.y0;
    engeller = [];
    const baseSize = clamp(Math.min(I.L, I.W, I.H) * 0.26, 3, 16);

    // Hazır model parçasını zemine oturtur; tutunma noktalarını ve balıkların kaçınacağı noktaları çıkarır
    const koy = (def, parca, x, z, s, { donus = 0, ayna = false, gomme = 0.02, yatir = 0, tutun = 6 } = {}) => {
      const m = new THREE.Mesh(parca.geo, parca.mat);
      m.scale.set(ayna ? -s : s, s, s);
      m.rotation.set(yatir, donus, 0, 'YXZ');
      m.castShadow = m.receiveShadow = true;
      // eğimli zeminde altı boşta kalmasın: ayak izinin alçak noktasına otur
      const bx = parca.boy.x * s * 0.4, bz = parca.boy.z * s * 0.4, kose = [[0, 0], [bx, bz], [-bx, bz], [bx, -bz], [-bx, -bz]].map(([a, b]) => surfaceY(clamp(x + a, -I.L / 2, I.L / 2), clamp(z + b, -I.W / 2, I.W / 2)));
      m.position.set(x, (Math.min(...kose) + kose[0]) / 2 - parca.boy.y * s * gomme, z);
      m.updateMatrix();
      g.add(m);
      const ornek = parca.ornek.map(o => ({ p: o.p.clone().applyMatrix4(m.matrix), n: o.n.clone().transformDirection(m.matrix) })).filter(o => o.p.y > kose[0] - 0.3);
      const esik = m.position.y + parca.boy.y * s * 0.28, tavan = m.position.y + parca.boy.y * s * (def.tur === 'odun' ? 0.74 : 1.1);
      uzakNoktalar(ornek.filter(o => o.n.y > 0.6 && o.p.y > esik && o.p.y < tavan), tutun).forEach(o => anchors.push({ ...o, ornek }));
      uzakNoktalar(ornek, 30).forEach(o => engeller.push(o.p));
      return m;
    };

    // büyük parçalar önce yerleşsin
    const sira = { dekor: 0, odun: 1, tas: 2 };
    const liste = state.hardscape.flatMap(({ def, adet }) => Array.from({ length: adet }, (_, k) => ({ def, k }))).sort((a, b) => sira[a.def.tur] - sira[b.def.tur]);
    liste.forEach(({ def, k }) => {
      const model = hazirModel.get(modelAdi(def)), ayna = k % 2 === 1;
      if (model) {
        const P = model.parcalar;
        if (def.id === 'nehir-tasi') {
          const c = pick([0.25, 0.8], baseSize * 0.9), n = 4 + Math.floor(r() * 3);
          for (let i = 0; i < n; i++) {
            const a = i * ALTIN + r(), u = Math.sqrt(i / n) * baseSize * 0.95, s = baseSize / 8 * (0.85 + r() * 0.4) * (i ? 0.85 : 1.15);
            koy(def, P[i % P.length], c.x + Math.cos(a) * u, c.z + Math.sin(a) * u * 0.7, s, { donus: r() * 6.28, gomme: -0.32, tutun: 2 });
          }
        } else if (def.id === 'dekor-kayalar') {
          // Sisli Doruklar: beş sivri kaya, ortada en yükseği
          const s = Math.min(1.15, (I.L - 4) / 24, (I.W - 3) / 15, su * 0.72 / 15.3), c = pick([0.35, 0.75], Math.min(10 * s, I.L / 3));
          [[0, -1.6, 0], [6.6, 0.6, 0.5], [-5.8, 0.8, 1.2], [3.2, 4.2, 2.1], [-2.6, 4.4, 3]].forEach(([x, z, d], i) => koy(def, P[i], c.x + (ayna ? -x : x) * s, c.z + z * s, s * (0.94 + r() * 0.12), { donus: d + r() * 0.8, tutun: 1 }));
        } else if (def.tur === 'tas') {
          const p = P[0], s = baseSize * (def.id === 'taslasmis-agac' ? 2.5 : def.id === 'kayrak' ? 2.2 : 1.9) * (0.82 + r() * 0.4) / p.boy.x * (k > 1 ? 0.7 : 1), R = p.boy.x * s * 0.46;
          const c = pick([0.3, 0.8], Math.min(R, I.L / 3));
          koy(def, p, c.x, c.z, s, { donus: def.id === 'kayrak' || def.id === 'taslasmis-agac' ? (r() - 0.5) * 1.1 : r() * 6.28, ayna, tutun: 5 });
        } else {
          const p = P[0], urun = def.tur === 'dekor';
          const s = Math.min(urun ? 1.15 : 1.5, (urun ? 0.52 : 0.66) * I.L / p.boy.x, (I.W - 3) / p.boy.z, su * (urun ? 0.7 : 0.86) / p.boy.y) * (k ? 0.82 : 1);
          const c = pick([0.42, 0.66], Math.min(p.boy.x * s * 0.42, I.L / 3));
          const zPay = Math.max(0, I.W / 2 - p.boy.z * s / 2 - 0.6);
          koy(def, p, c.x, clamp(c.z, -zPay, zPay), s, { donus: (r() - 0.5) * (urun ? 0.5 : 0.6), ayna, gomme: urun ? 0.012 : 0.02, tutun: 7 });
        }
        return;
      }
      // Model henüz inmedi ya da yüklenemedi: kodla çizilen hali
      const isaret = (x, y, z) => anchors.push({ p: new THREE.Vector3(x, y, z), n: new THREE.Vector3(0, 1, 0), ornek: null });
      if (def.tur === 'dekor') return;
      if (def.tur === 'tas') {
        const s = baseSize * (0.8 + r() * 0.45), c = pick([0.3, 0.85], s), m = buildRock(def.id, s, r, NEHIR_RENK[Math.floor(r() * NEHIR_RENK.length)]), y = surfaceY(c.x, c.z) - s * 0.12;
        m.position.set(c.x, y, c.z);
        m.rotation.y = r() * Math.PI * 2;
        g.add(m);
        isaret(c.x, y + s * TAS_STIL[def.id].scale[1] * 0.9, c.z);
      } else {
        const w = buildWood(def.id, I, r, def.renk), c = pick([0.35, 0.8], Math.min(w.userData.radius, I.L / 3));
        w.position.set(c.x, surfaceY(c.x, c.z) - 0.4, c.z);
        w.rotation.y = (r() - 0.5) * 0.8;
        g.add(w);
        w.updateMatrixWorld(true);
        w.userData.tips.filter((_, i) => i % 2 === 0).slice(0, 6).forEach(t => { const p = t.clone().applyMatrix4(w.matrixWorld).sub(g.position); isaret(p.x, p.y, p.z); });
      }
    });
    // epifitler tek parçaya yığılmasın: farklı parçaların noktaları dönüşümlü gelsin
    return anchors.map((a, i) => [r() + (i % 5) * 0.4, a]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
  }

  function buildPlants(g, pick, r, anchors) {
    const I = state.interior;
    const items = [];
    state.plants.forEach(({ plant, adet }) => { for (let i = 0; i < adet; i++) items.push(plant); });
    const zOf = p => zone(p.bilgi[5]).z?.[0] ?? 0;
    items.sort((a, b) => zOf(b) - zOf(a));
    let anchorIdx = 0;
    bitkiDip = [];
    const seyrek = clamp(14 / Math.max(1, items.length), 0.45, 1); // kalabalık düzenlerde kare hızı korunsun

    items.forEach(p => {
      const d = BITKI_3D[p.foto];
      if (!d) return;
      const zn = zone(p.bilgi[5]);
      if (d.tip === 'yuzen') {
        const f = buildFloating(p.foto, r);
        f.position.set((r() - 0.5) * Math.max(0, I.L - 10), I.waterTop, (r() - 0.5) * Math.max(0, I.W - 10));
        g.add(f);
        return;
      }
      if (zn.yuzen) zn.z = [0.05, 0.4];
      if (d.tip === 'hali') {
        const pw = Math.min(I.L * 0.45, 30), pd = Math.min(I.W * 0.35, 14);
        const c = pick(zn.z, Math.min(pw, pd) / 2);
        g.add(buildHali(d, r, { x: c.x, z: c.z, pw, pd }, surfaceY, I, seyrek));
        return;
      }
      // Epifitler: akvaryumda taş/kök varsa onların üzerine tutunsun
      if (d.taban && anchors.length) {
        const a = anchors[anchorIdx++ % anchors.length];
        const ornek = a.ornek ? a.ornek.map(o => ({ p: o.p.clone().sub(a.p), n: o.n })) : null;
        const plant = buildPlant(p.foto, r, Math.max(3, I.waterTop - a.p.y - 1), { ornek: ornek || [{ p: new THREE.Vector3(), n: a.n }], seyrek });
        plant.position.copy(a.p);
        g.add(plant);
        return;
      }
      const radius = d.tip === 'govde' ? 3.5 : d.tip === 'rozet' ? Math.min(between(r, d.boy) * 0.6, 12) : d.taban === 'kutuk' ? 7 : 4;
      const spot = pick(zn.z || [0.3, 0.7], radius);
      const y = surfaceY(spot.x, spot.z);
      bitkiDip.push({ x: spot.x, y, z: spot.z, r: d.tip === 'rozet' ? 2.6 : 3.6, g: 0.42 });
      const plant = buildPlant(p.foto, r, Math.max(3, I.waterTop - y - 1), { seyrek });
      plant.position.set(spot.x, y - (d.taban ? 0.4 : 0.2), spot.z);
      plant.rotation.y = r() * Math.PI * 2;
      g.add(plant);
    });
  }

  // Yüzen balıklar: hedefe doğru süzülür, yavaş döner, taş ve köklerin çevresinden dolaşır
  let swimmers = [], engeller = [], bitkiDip = [];
  function buildFish(g) {
    const I = state.interior;
    swimmers = [];
    const r = rng(state.seed * 71 + 9);
    const water = I.waterTop - I.y0;
    const schools = {};
    state.fish.forEach(({ def, adet }) => {
      for (let k = 0; k < adet; k++) {
        const m = buildFishModel(def.id, r);
        if (!m) return; // modeli inince sahne yenilenir
        const [b0, b1] = def.bolge;
        const f = {
          def, obj: m, speed: m.userData.B.hiz || 4,
          pos: new THREE.Vector3((r() - 0.5) * Math.max(0, I.L - 10), I.y0 + water * between(r, [b0, b1]) + 1, (r() - 0.5) * Math.max(0, I.W - 8)),
          hiz: new THREE.Vector3(r() > 0.5 ? 1 : -1, 0, (r() - 0.5) * 0.6), donus: 0, yon: null,
          target: new THREE.Vector3(), phase: r() * 10, wait: 0,
          zone: [b0, b1], offset: new THREE.Vector3((r() - 0.5) * 11, (r() - 0.5) * 4.5, (r() - 0.5) * 6),
        };
        if (def.suru) { schools[def.id] = schools[def.id] || { target: new THREE.Vector3(), timer: 0 }; f.school = schools[def.id]; }
        m.position.copy(f.pos);
        m.lookAt(_goal.copy(f.pos).add(f.hiz));
        g.add(m);
        swimmers.push(f);
      }
    });
    swimmers.forEach(f => pickTarget(f, r));
    Object.values(schools).forEach(sc => { sc.target.copy(swimmers.find(f => f.school === sc).pos); });
  }
  function pickTarget(f, r = Math.random) {
    const I = state.interior, water = I.waterTop - I.y0, m = f.obj.userData.len * 0.6 + 1;
    const x = (r() - 0.5) * Math.max(1, I.L - m * 2), z = (r() - 0.5) * Math.max(1, I.W - m * 2);
    const y = clamp(I.y0 + water * between(r, f.zone), surfaceY(x, z) + (f.obj.userData.dip ? f.obj.userData.taban : f.obj.userData.yari + 1.2), I.waterTop - Math.max(1.8, f.obj.userData.yari + 0.4));
    f.target.set(x, y, z);
  }
  const _dir = new THREE.Vector3(), _look = new THREE.Object3D(), _goal = new THREE.Vector3(), _itme = new THREE.Vector3();
  function updateFish(dt, t) {
    if (!swimmers.length) return;
    const I = state.interior;
    const schoolsSeen = new Set();
    swimmers.forEach(f => {
      const ud = f.obj.userData, h = ud.hareket;
      if (f.school && !schoolsSeen.has(f.school)) {
        schoolsSeen.add(f.school);
        f.school.timer -= dt;
        if (f.school.timer <= 0) { const tmp = { ...f, target: f.school.target }; pickTarget(tmp); f.school.timer = 5 + Math.random() * 5; }
      }
      _goal.copy(f.school ? f.school.target : f.target);
      if (f.school) _goal.add(f.offset);
      if (ud.dip) _goal.y = surfaceY(clamp(f.pos.x, -I.L / 2, I.L / 2), clamp(f.pos.z, -I.W / 2, I.W / 2)) + ud.taban + (ud.B.zipla ? Math.max(0, Math.sin(t * 0.23 + f.phase) - 0.86) * 30 : 0); // arada yüzeye doğru sıçrar
      _dir.subVectors(_goal, f.pos);
      const d = _dir.length();
      if (!f.school && d < 2) { pickTarget(f); if (ud.B.dinlen) f.wait = ud.B.dinlen[0] + Math.random() * (ud.B.dinlen[1] - ud.B.dinlen[0]); }
      f.wait = Math.max(0, f.wait - dt);
      if (f.school && ud.dip && !f.wait && Math.random() < dt * 0.12) f.wait = 1 + Math.random() * 3; // dipte yem arar
      const sp = f.wait > 0 ? (ud.dip ? 0.03 : 0.25) : Math.min(f.speed, 0.5 + d * 0.8) * (0.72 + 0.28 * Math.sin(t * 0.7 + f.phase));
      _dir.normalize().multiplyScalar(sp);
      // taş, kök ve dekorların yüzey noktalarından uzak dur
      const pay = ud.len * 0.32 + 1.1;
      _itme.set(0, 0, 0);
      for (const e of engeller) {
        const dx = f.pos.x - e.x, dy = f.pos.y - e.y, dz = f.pos.z - e.z, q = dx * dx + dy * dy + dz * dz;
        if (q < pay * pay) { const k = (1 - Math.sqrt(q) / pay) / (Math.sqrt(q) + 0.05); _itme.x += dx * k; _itme.y += (ud.dip ? 0.2 : 1) * dy * k; _itme.z += dz * k; }
      }
      // sürüdeki komşulara değme
      for (const o of swimmers) if (o !== f) { const q = f.pos.distanceTo(o.pos), b = (ud.len + o.obj.userData.len) * 0.32; if (q < b && q > 1e-3) _itme.addScaledVector(_look.position.subVectors(f.pos, o.pos), (b - q) / q * 0.5); }
      _dir.addScaledVector(_itme, 5);
      _dir.clampLength(0, f.speed * 1.4);
      f.hiz.lerp(_dir, Math.min(1, dt * (ud.B.donme || 1.8)));
      f.pos.addScaledVector(f.hiz, dt);
      const m = ud.len * 0.42 + 0.3;
      f.pos.x = clamp(f.pos.x, -I.L / 2 + m, Math.max(-I.L / 2 + m, I.L / 2 - m));
      f.pos.z = clamp(f.pos.z, -I.W / 2 + Math.min(m, I.W * 0.3), I.W / 2 - Math.min(m, I.W * 0.3));
      f.pos.y = clamp(f.pos.y, surfaceY(f.pos.x, f.pos.z) + (ud.dip ? ud.taban : ud.yari), Math.max(I.waterTop - Math.max(1.2, ud.yari), I.y0 + 2));
      f.obj.position.copy(f.pos);
      f.obj.position.y += Math.sin(t * 0.9 + f.phase) * (ud.dip ? (ud.B.zipla ? 0.04 : 0) : 0.18);
      const hiz = f.hiz.length();
      if (hiz > 0.12) {
        _look.position.copy(f.pos);
        const yatay = Math.hypot(f.hiz.x, f.hiz.z) + 0.25, egim = ud.dip && !ud.B.zipla ? 0.05 : 0.32; // balık yatay durur, dik yüzmez
        _look.lookAt(f.pos.x + f.hiz.x, f.pos.y + clamp(f.hiz.y * 0.45, -yatay * egim, yatay * egim), f.pos.z + f.hiz.z);
        f.obj.quaternion.slerp(_look.quaternion, Math.min(1, dt * 2.6));
      }
      // dönerken gövde kıvrılır
      const yon = Math.atan2(f.hiz.x, f.hiz.z), fark = f.yon === null ? 0 : Math.atan2(Math.sin(yon - f.yon), Math.cos(yon - f.yon));
      f.yon = yon;
      f.donus = lerp(f.donus, clamp(fark / Math.max(dt, 1e-3), -1.6, 1.6), Math.min(1, dt * 3));
      h.uDonus.value = f.donus * 0.5;
      const oran = clamp(hiz / f.speed, 0, 1.3);
      h.uGuc.value = 0.35 + 0.75 * oran;
      h.uVurus.value += dt * ud.vurus * (0.45 + 0.7 * oran);
      h.uSalin.value += dt * (ud.B.salin || 4) * (0.7 + 0.5 * oran);
    });
  }

  let atilacak = []; // eski içerik, yenisi bir kez çizildikten sonra silinir (gölgelendiriciler yeniden derlenmesin)
  function rebuildContent() {
    if (contentGroup) { root.remove(contentGroup); atilacak.push(contentGroup); }
    contentGroup = new THREE.Group();
    waterSurface = particles = null;
    engeller = [];
    const I = state.interior;
    if (I) {
      U.uWaterTop.value = I.waterTop;
      U.uYari.value.set(I.L / 2, I.W / 2);
      U.uFloor.value = I.y0 + state.kalinlik;
      buildSubstrate(contentGroup);
      const r = rng(state.seed * 131 + 17);
      const pick = spotPicker(r);
      const anchors = buildHardscape(contentGroup, pick, rng(state.seed * 53 + 5));
      buildPlants(contentGroup, pick, r, anchors);
      zeminGolgesi([...engeller, ...bitkiDip]);
      buildWater(contentGroup);
      buildFish(contentGroup);
    }
    root.add(contentGroup);
  }

  // Sahnede gereken modelleri indirip içeriği yeniler. İlk açılışta kısa süre beklenir; sonra gelen modeller sahneye eklenir.
  let istekNo = 0, ilkKurulum = true, sonYenileme = Promise.resolve();
  function gerekliModeller() {
    const s = new Set(state.hardscape.map(x => modelAdi(x.def)));
    state.fish.forEach(x => s.add(BALIK_MODEL[x.def.id].dosya));
    if (!state.hardscape.length) state.plants.forEach(({ plant }) => { const t = BITKI_3D[plant.foto]?.taban; if (t) s.add(t === 'tas' ? 'tas-seiryu' : 'odun-malezya'); });
    return [...s].filter(a => !hazirModel.has(a));
  }
  function icerikYenile() {
    const no = ++istekNo, eksik = gerekliModeller(), ilk = ilkKurulum;
    ilkKurulum = false;
    if (!eksik.length) { rebuildContent(); return (sonYenileme = Promise.resolve()); }
    const hepsi = Promise.all(eksik.map(modelYukle));
    sonYenileme = Promise.race([hepsi, new Promise(r => setTimeout(r, ilk ? 900 : 2500, 'gec'))]).then(s => {
      if (no !== istekNo) return;
      rebuildContent();
      if (s === 'gec') hepsi.then(() => { if (no === istekNo) rebuildContent(); });
    });
    return sonYenileme;
  }

  function fitLights() {
    const I = state.interior;
    if (!I) return;
    const top = state.model.tip === 'kutu' ? state.model.H + 6.4 : I.waterTop + 12;
    area.width = I.L * 0.88;
    area.height = Math.max(3, I.W * 0.18);
    area.intensity = 3.5;
    area.position.set(0, top, 0);
    area.lookAt(0, 0, 0);
    const span = Math.max(I.L, I.W) * 0.75 + 10;
    sun.position.set(span * 0.25, I.waterTop + 120, span * 0.35);
    sun.target.position.set(0, I.y0, 0);
    const cam = sun.shadow.camera;
    cam.left = cam.bottom = -span; cam.right = cam.top = span;
    cam.near = 1; cam.far = 400;
    cam.updateProjectionMatrix();
    floor.position.y = I.floorY;
    floor.scale.set(span * 1.8, span * 1.8, 1); // gölge düzlemi ufka uzanmasın
    contact.position.y = I.floorY + 0.02;
  }

  function frame() {
    const box = new THREE.Box3().setFromObject(root);
    const size = box.getSize(new THREE.Vector3());
    const center = box.getCenter(new THREE.Vector3());
    const maxDim = Math.max(size.x, size.y * 1.3, size.z);
    contact.scale.set(size.x * 1.5 + 10, size.z * 2 + 10, 1);
    controls.target.copy(center);
    const dist = maxDim / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2))) * 1.3 / Math.min(1, camera.aspect * 0.9);
    const dir = new THREE.Vector3(0.45, 0.17, 1).normalize();
    camera.position.copy(center).addScaledVector(dir, dist);
    controls.minDistance = maxDim * 0.35;
    controls.maxDistance = dist * 3;
    camera.near = Math.max(0.1, dist / 300);
    camera.far = dist * 12;
    camera.updateProjectionMatrix();
    controls.update();
  }

  let lastSizeKey = '';
  async function rebuildTank() {
    if (tankGroup) { root.remove(tankGroup); disposeTree(tankGroup); tankGroup = null; }
    try {
      tankGroup = state.model.tip === 'kutu' ? buildBoxTank() : await buildCustomTank(state.model);
    } catch (err) {
      onModelError?.(err);
      state.model = { tip: 'kutu', L: 60, W: 30, H: 36, cam: 0.6 };
      tankGroup = buildBoxTank();
    }
    root.add(tankGroup);
    fitLights();
    rebuildContent();
    const key = [state.model.tip, state.model.L, state.model.W, state.model.H].join('|');
    if (key !== lastSizeKey) { lastSizeKey = key; frame(); }
  }

  /* --- Döngü --- */
  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    if (composer) {
      composer.setPixelRatio(renderer.getPixelRatio());
      composer.setSize(w, h);
    }
  }
  new ResizeObserver(resize).observe(container);
  applyQuality();

  renderer.domElement.addEventListener('pointerdown', () => { controls.autoRotate = false; api.onAutoRotate?.(false); });

  const clock = new THREE.Clock();
  const up = new THREE.Vector3();
  let fpsFrames = 0, fpsTime = 0, fpsChecked = false;
  let hazir = false; // gölgelendiriciler arka planda derlenene kadar çizme (sayfa kilitlenmesin)
  function render() {
    if (state.quality === 'yuksek' && composer) composer.render();
    else renderer.render(scene, camera);
  }
  renderer.setAnimationLoop(() => {
    if (!hazir) { clock.getDelta(); return; }
    const dt = Math.min(clock.getDelta(), 0.1);
    U.uTime.value += dt;
    controls.update();
    up.set(0, 1, 0).transformDirection(camera.matrixWorldInverse);
    U.uLightView.value.copy(up);
    if (waterSurface) waterSurface.material.normalMap.offset.set(U.uTime.value * 0.012, U.uTime.value * 0.007);
    updateFish(dt, U.uTime.value);
    if (particles) {
      const a = particles.geometry.attributes.position, b = particles.userData.bounds;
      for (let i = 0; i < a.count; i++) {
        let y = a.getY(i) + dt * 0.25 * (0.3 + ((i * 37) % 10) / 10);
        if (y > b.y0 + b.h) y = b.y0;
        a.setY(i, y);
        a.setX(i, a.getX(i) + Math.sin(U.uTime.value * 0.5 + i) * dt * 0.05);
      }
      a.needsUpdate = true;
    }
    render();
    if (atilacak.length) { atilacak.forEach(disposeTree); atilacak = []; }
    // İlk saniyelerde kare hızı düşükse kaliteyi otomatik dengeliye al
    if (!fpsChecked && state.quality === 'yuksek') {
      fpsFrames++; fpsTime += dt;
      if (fpsTime > 3) {
        fpsChecked = true;
        if (fpsFrames / fpsTime < 22) { api.setQuality('dengeli'); onQuality?.('dengeli', true); }
      }
    }
  });

  const api = {
    onAutoRotate: null,
    // İlk sahne kurulduktan sonra bir kez çağrılır
    async hazirla() {
      try {
        await sonYenileme;
        const eski = renderer.getRenderTarget();
        renderer.setRenderTarget(state.quality === 'yuksek' && composer ? composer.readBuffer : null);
        renderer.compile(scene, camera);
        renderer.setRenderTarget(eski);
        // compileAsync yerine kendi beklememiz: sahne bu sırada yenilenirse o hata veriyor
        const son = performance.now() + 4000;
        while (performance.now() < son && !renderer.info.programs.every(p => p.isReady())) await new Promise(r => setTimeout(r, 16));
      } catch { /* desteklenmiyorsa ilk karede derlenir */ }
      hazir = true;
    },
    async setModel(m) { state.model = { ...m }; await rebuildTank(); },
    get interior() { return state.interior; },
    get kamera() { return { camera, controls, renderer, scene }; },
    get baliklar() { return swimmers; },
    setSubstrate(zemin, kalinlik) { state.zemin = zemin; state.kalinlik = kalinlik; icerikYenile(); },
    setPlants(list) { state.plants = list; icerikYenile(); },
    setHardscape(list) { state.hardscape = list; icerikYenile(); },
    setFish(list) { state.fish = list; icerikYenile(); },
    setFon(fon) { state.fon = fon; rebuildContent(); },
    setAll({ zemin, kalinlik, plants, hardscape, fish, fon }) {
      if (zemin !== undefined) { state.zemin = zemin; state.kalinlik = kalinlik; }
      if (fon) state.fon = fon;
      if (plants) state.plants = plants;
      if (hardscape) state.hardscape = hardscape;
      if (fish) state.fish = fish;
      return icerikYenile();
    },
    shuffle() { state.seed = (state.seed * 16807 + 11) % 2147483647; icerikYenile(); return state.seed; },
    setSeed(s) { state.seed = s; },
    get seed() { return state.seed; },
    setAutoRotate(on) { controls.autoRotate = on; },
    setQuality(q) { state.quality = q; fpsChecked = true; applyQuality(); },
    get quality() { return state.quality; },
    resetView() { frame(); },
    snapshot() { render(); return renderer.domElement.toDataURL('image/png'); },
    avgSubstrate() {
      const I = state.interior;
      if (!I || state.zemin === 'yok') return 0;
      let s = 0, n = 0;
      for (let i = 0; i <= 10; i++) for (let j = 0; j <= 6; j++) { s += surfaceY(lerp(-I.L / 2, I.L / 2, i / 10), lerp(-I.W / 2, I.W / 2, j / 6)) - I.y0; n++; }
      return s / n;
    },
    has3D: foto => !!BITKI_3D[foto],
  };
  // Mobil ve dokunmatik cihazlarda dengeli kaliteyle başla
  if (matchMedia('(pointer: coarse)').matches || container.clientWidth < 700) api.setQuality('dengeli');
  return api;
}
