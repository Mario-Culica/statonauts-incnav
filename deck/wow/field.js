/* Background particle field (Three.js). Each particle is a statistic: scattered and drifting on the cover,
   dimmed behind the charts, and gathered into one ring ("home") on the closing slide. */
import * as THREE from 'three';
const canvas = document.getElementById('field');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(55, 1, 0.1, 100);
camera.position.z = 14;
const N = 3600, pos = new Float32Array(N * 3), A = new Float32Array(N * 3), Bh = new Float32Array(N * 3), col = new Float32Array(N * 3), ph = new Float32Array(N);
const cool = new THREE.Color('#3fcf9e'), warm = new THREE.Color('#ff8a5c'), pale = new THREE.Color('#cfe9e2');
for (let i = 0; i < N; i++) {
  // A: a wide drifting field; B: a ring with a soft halo
  A[i * 3] = (Math.random() - 0.5) * 34; A[i * 3 + 1] = (Math.random() - 0.5) * 20; A[i * 3 + 2] = (Math.random() - 0.5) * 14;
  const t = Math.random() * Math.PI * 2, r = 4.0 + (Math.random() - 0.5) * (Math.random() < 0.8 ? 0.5 : 2.4);
  Bh[i * 3] = Math.cos(t) * r + 7.6; Bh[i * 3 + 1] = Math.sin(t) * r; Bh[i * 3 + 2] = (Math.random() - 0.5) * 0.8;
  const c = Math.random() < 0.06 ? warm : Math.random() < 0.5 ? cool : pale;
  col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b; ph[i] = Math.random() * 6.28;
}
pos.set(A);
const geo = new THREE.BufferGeometry();
geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
const sprite = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.35, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const mat = new THREE.PointsMaterial({ size: 0.16, map: sprite, vertexColors: true, transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending });
const pts = new THREE.Points(geo, mat);
scene.add(pts);
const S = { morph: 0, op: 0.9, spin: 1 };
const MODES = { cover: { morph: 0, op: 0.95 }, close: { morph: 1, op: 1 } };
window.addEventListener('wow:slide', (e) => {
  const m = MODES[e.detail.name] || { morph: 0, op: 0.22 };
  if (window.gsap && !reduced) gsap.to(S, { morph: m.morph, op: m.op, duration: m.morph ? 3.2 : 1.6, ease: 'power2.inOut' });
  else Object.assign(S, m);
});
let mx = 0, my = 0;
addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; });
function size() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
addEventListener('resize', size); size();
const clock = new THREE.Clock();
function frame() {
  const t = clock.getElapsedTime(), k = S.morph;
  for (let i = 0; i < N; i++) {
    const j = i * 3, w = reduced ? 0 : Math.sin(t * 0.4 + ph[i]) * 0.25;
    const ax = A[j] + (reduced ? 0 : Math.sin(t * 0.07 + ph[i]) * 0.6), ay = A[j + 1] + w;
    pos[j] = ax + (Bh[j] - ax) * k; pos[j + 1] = ay + (Bh[j + 1] - ay) * k; pos[j + 2] = A[j + 2] + (Bh[j + 2] - A[j + 2]) * k;
  }
  geo.attributes.position.needsUpdate = true;
  mat.opacity = S.op;
  pts.rotation.z = reduced ? 0 : t * 0.012 * (1 - k);
  camera.position.x += (mx * 1.4 - camera.position.x) * 0.04; camera.position.y += (-my * 0.9 - camera.position.y) * 0.04; camera.lookAt(0, 0, 0);
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();
