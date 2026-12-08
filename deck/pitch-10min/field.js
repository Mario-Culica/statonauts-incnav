/* Background particle field (Three.js). Each particle stands for information about people who fled to Romania.
   Cover: scattered and drifting. Information slide: only the share that reaches the public stays lit (from the results).
   Close: the particles gather into the shape of Romania, drawn from the GISCO county boundaries in data.js. */
import * as THREE from 'three';
const W = window.WOW || {};
const canvas = document.getElementById('field');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(55, 1, 0.1, 100);
camera.position.z = 14;

const N = 3600;
const share = W.levels ? W.levels[1].bits / W.levels[0].bits : 0.02; // published nationally / produced
const NH = Math.max(1, Math.round(N * share)), NM = N - NH;

// target shape: Romania, sampled from the county outlines
function romaniaPoints(n) {
  const out = new Float32Array(n * 3);
  if (!W.counties) { for (let i = 0; i < n; i++) { const t = Math.random() * 6.283, r = 4; out[i * 3] = Math.cos(t) * r + 7; out[i * 3 + 1] = Math.sin(t) * r; } return out; }
  const xs = [], ys = [];
  W.counties.forEach(c => { const v = c.d.match(/-?\d+(\.\d+)?/g).map(Number); for (let i = 0; i + 1 < v.length; i += 2) { xs.push(v[i]); ys.push(v[i + 1]); } });
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const CW = 420, k = CW / (x1 - x0), CH = Math.ceil((y1 - y0) * k);
  const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH;
  const g = cv.getContext('2d'); g.setTransform(k, 0, 0, k, -x0 * k, -y0 * k); g.fillStyle = '#fff';
  W.counties.forEach(c => g.fill(new Path2D(c.d)));
  const px = g.getImageData(0, 0, CW, CH).data;
  const worldW = 10.5, s = worldW / CW, cx = 6.6, cy = 0.2;
  let i = 0, guard = 0;
  while (i < n && guard < n * 200) {
    guard++;
    const x = Math.random() * CW, y = Math.random() * CH;
    if (px[((y | 0) * CW + (x | 0)) * 4 + 3] > 128) { out[i * 3] = cx + (x - CW / 2) * s; out[i * 3 + 1] = cy - (y - CH / 2) * s; out[i * 3 + 2] = (Math.random() - 0.5) * 0.5; i++; }
  }
  return out;
}

const sprite = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.35, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();

function cloud(n, colours, size) {
  const A = new Float32Array(n * 3), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), ph = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    A[i * 3] = (Math.random() - 0.5) * 34; A[i * 3 + 1] = (Math.random() - 0.5) * 20; A[i * 3 + 2] = (Math.random() - 0.5) * 14;
    const c = colours(); col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b; ph[i] = Math.random() * 6.28;
  }
  pos.set(A);
  const B = romaniaPoints(n);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const mat = new THREE.PointsMaterial({ size, map: sprite, vertexColors: true, transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending });
  const pts = new THREE.Points(geo, mat); scene.add(pts);
  return { A, B, pos, ph, geo, mat, pts, n };
}
const cool = new THREE.Color('#3fcf9e'), pale = new THREE.Color('#cfe9e2'), warm = new THREE.Color('#ff8a5c');
const main = cloud(NM, () => (Math.random() < 0.5 ? cool : pale), 0.16);
const hi = cloud(NH, () => warm, 0.2);

const S = { morph: 0, op: 0.95, hiOp: 0.95, hiSize: 0.2, bang: reduced ? 1 : 0, warp: 0, spin: 0, flow: 0, rise: 0, flowOff: 0, riseOff: 0 };
const MODES = {
  cover: { morph: 0, op: 0.95, hiOp: 0.95, hiSize: 0.2 },
  levels: { morph: 0, op: 0.04, hiOp: 1, hiSize: 0.55 },
  close: { morph: 1, op: 1, hiOp: 1, hiSize: 0.22 },
  basket: { morph: 0, op: 0.3, hiOp: 0.4, hiSize: 0.2, flow: 0.35 },
  ind1: { morph: 0, op: 0.25, hiOp: 0.3, hiSize: 0.2, flow: 0.35 }, ind2: { morph: 0, op: 0.25, hiOp: 0.3, hiSize: 0.2, flow: 0.35 }, ind3: { morph: 0, op: 0.25, hiOp: 0.3, hiSize: 0.2, flow: 0.35 },
  anatomy: { morph: 0, op: 0.55, hiOp: 0.7, hiSize: 0.24, flow: 1.4 },
  path: { morph: 0, op: 0.55, hiOp: 0.8, hiSize: 0.22, rise: 1.2 },
  ask2: { morph: 0, op: 0.35, hiOp: 0.5, hiSize: 0.2, rise: 0.4 },
  people: { morph: 0, op: 1, hiOp: 0.95, hiSize: 0.24 }
};
// a slide can ask the field for a state change mid-slide (the people slide fades the dots)
window.addEventListener('wow:field', (e) => { if (window.gsap && !reduced) gsap.to(S, { ...e.detail, duration: 2.4, ease: 'power2.inOut' }); else Object.assign(S, e.detail); });
const DIM = { morph: 0, op: 0.2, hiOp: 0.2, hiSize: 0.2 };
let first = true;
window.addEventListener('wow:slide', (e) => {
  const m = Object.assign({ flow: 0, rise: 0 }, MODES[e.detail.name] || DIM);
  if (window.gsap && !reduced) {
    if (first) { gsap.to(S, { bang: 1, duration: 3.4, ease: 'expo.out' }); first = false; }
    else gsap.fromTo(S, { warp: 1 }, { warp: 0, duration: 1.3, ease: 'power3.out' });
    gsap.to(S, { spin: S.spin + 0.18, duration: 1.4, ease: 'power3.out' });
  } else S.bang = 1;
  if (window.gsap && !reduced) gsap.to(S, { ...m, duration: m.morph ? 3.2 : 1.6, ease: 'power2.inOut' });
  else Object.assign(S, m);
});
if (window.__wowSlide) window.dispatchEvent(new CustomEvent('wow:slide', { detail: { name: window.__wowSlide } }));
let mx = 0, my = 0;
addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; });
function size() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
addEventListener('resize', size); size();
const clock = new THREE.Clock();
function step(c, t, k) {
  const { A, B, pos, ph, n } = c;
  for (let i = 0; i < n; i++) {
    const j = i * 3, w = reduced ? 0 : Math.sin(t * 0.4 + ph[i]) * 0.25;
    const fx = ((A[j] + S.flowOff + 17) % 34 + 34) % 34 - 17, fy = ((A[j + 1] + S.riseOff + 10) % 20 + 20) % 20 - 10;
    const b = S.bang, ax = (fx + (reduced ? 0 : Math.sin(t * 0.07 + ph[i]) * 0.6)) * b, ay = (fy + w) * b;
    const bw = reduced ? 0 : Math.sin(t * 1.3 + ph[i]) * 0.03;
    pos[j] = ax + (B[j] + bw - ax) * k; pos[j + 1] = ay + (B[j + 1] + bw - ay) * k; pos[j + 2] = A[j + 2] * S.bang + (B[j + 2] - A[j + 2] * S.bang) * k;
  }
  c.geo.attributes.position.needsUpdate = true;
  c.pts.rotation.z = reduced ? 0 : (t * 0.012 + S.spin) * (1 - k);
}
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05), t = clock.elapsedTime;
  if (!reduced) { S.flowOff += S.flow * dt * 3.2; S.riseOff += S.rise * dt * 1.6; }
  step(main, t, S.morph); step(hi, t, S.morph);
  main.mat.opacity = S.op; hi.mat.opacity = S.hiOp * (reduced ? 1 : 0.85 + 0.15 * Math.sin(t * 2.4)); hi.mat.size = S.hiSize;
  camera.position.z = 14 - S.warp * 5; camera.fov = 55 + S.warp * 18; camera.updateProjectionMatrix();
  camera.position.x += (mx * 1.4 - camera.position.x) * 0.04; camera.position.y += (-my * 0.9 - camera.position.y) * 0.04; camera.lookAt(0, 0, 0);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();
