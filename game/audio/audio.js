/* HLS PRO sound player. No dependencies. See README.md in this folder.
   Positions are in meters, y points down (screen direction). Unknown names are silent. */
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
const smooth = (cur, to, dt, t) => cur + (to - cur) * (1 - Math.exp(-dt / t));
const pick = a => a[(Math.random() * a.length) | 0];

/* Which engine recording each vehicle uses. pitch: bigger engine = lower. cut: how open the exhaust is (Hz at full gas).
   gain: loudness. red: top engine speed. gears: number of gears. */
const V = (fam, o = {}) => ({ fam, pitch: 1, cut: 5000, gain: 1, red: 5200, gears: 5, ...o });
export const VEHICLES = {
  v01: V('pickup_old', { cut: 3200, red: 4000, gears: 4 }), v02: V('diesel_pickup', { gain: 1.1, red: 3200, cut: 3600 }),
  v03: V('v8_modern', { pitch: 1.08, cut: 4600, gears: 8 }), v04: V('v8_modern', { pitch: .94, cut: 3400, gain: .85, gears: 6 }),
  v05: V('super', { pitch: .84, cut: 7500, gain: 1.1, red: 6700, gears: 7 }), v06: V('super', { pitch: 1.06, cut: 9000, gain: 1.05, red: 8000, gears: 7 }),
  v07: V('gt', { pitch: .82, cut: 6000, red: 6000 }), v08: V('super', { pitch: 1.0, cut: 8000, red: 8000, gears: 6 }),
  v09: V('gt', { pitch: 1.0, cut: 8000, gain: 1.15, red: 7500 }), v10: V('super', { pitch: 1.12, cut: 7000, gain: 1.1, red: 7500 }),
  v11: V('v8_classic', { pitch: 1.05, cut: 5200, red: 5800 }), v12: V('v8_classic', { pitch: .92, cut: 5600, gain: 1.1, red: 5500, gears: 4 }),
  v13: V('v8_modern', { pitch: .88, cut: 5600, gain: 1.05, red: 6000, gears: 8 }), v14: V('v8_classic', { pitch: 1.0, cut: 5000, red: 5500, gears: 4 }),
  v15: V('v8_modern', { pitch: .98, cut: 2300, gain: .7, gears: 4 }), v16: V('smooth', { cut: 2600, gain: .75, red: 6000, gears: 4, auto: 1 }),
  v17: V('car4', { pitch: .97, cut: 2700, gain: .7, red: 6000, gears: 6, auto: 1 }), v18: V('pickup_old', { pitch: .93, cut: 2600, gain: .85, red: 4200, gears: 3 }),
  v19: V('v8_classic', { pitch: .8, cut: 1900, gain: .75, red: 4200, gears: 3 }), v20: V('car4_80s', { cut: 2300, gain: .85, red: 4800, gears: 3, auto: 1 }),
  v21: V('smooth', { pitch: .72, cut: 1300, gain: .5, red: 5800, gears: 8 }), v22: V('v8_modern', { pitch: .84, cut: 7000, gain: 1.2, red: 6200, gears: 8 }),
  v23: V('smooth', { pitch: 1.03, cut: 3000, gain: .8, red: 6200, gears: 4, auto: 1 }), v24: V('car4', { pitch: 1, cut: 3200, gain: .75, red: 6300, gears: 6, auto: 1 }),
  v25: V('car4_80s', { pitch: 1.02, cut: 2500, gain: .88, red: 4900, gears: 3, auto: 1 }), v26: V('smooth', { pitch: .75, cut: 1500, gain: .55, red: 6000, gears: 8 }),
  v28: V('v8_modern', { pitch: .9, cut: 2100, gain: .75, gears: 4 }), v29: V('car4', { pitch: 1.08, cut: 3000, gain: .75, red: 6200, gears: 6, auto: 1 }),
  v30: V('smooth', { pitch: .85, cut: 1800, gain: .6, red: 6200, gears: 8 }), v31: V('pickup_old', { pitch: 1.02, cut: 2700, gain: .9, red: 4600, gears: 4 }),
  v32: V('v8_classic', { pitch: .9, cut: 2600, gain: .85, red: 4800, gears: 4 }), v33: V('pickup_old', { pitch: .97, cut: 2400, gain: .85, red: 4400, gears: 4 }),
  v34: V('pickup_old', { pitch: 1.0, cut: 2100, gain: .8, red: 4400, gears: 4 }), v35: V('van', { cut: 3000, gain: .85, red: 4000, gears: 6 }),
  v36: V('van', { pitch: 1.05, cut: 2500, gain: .8, red: 4000, gears: 6 }), v37: V('v8_modern', { pitch: 1.0, cut: 3400, gain: .85, gears: 4 }),
  v39: V('car4', { pitch: .98, cut: 3200, gain: .8, red: 6000, gears: 6 }), v40: V('v8_modern', { pitch: .92, cut: 2700, gain: .85, gears: 4 }),
  v41: V('car4', { pitch: 1.12, cut: 3200, gain: .8, red: 6000, gears: 6 }), v42: V('diesel_pickup', { pitch: 1.12, cut: 3200, gain: .95, red: 3000 }),
  v43: V('van', { pitch: .85, cut: 3000, gain: .95, red: 3200, gears: 6 }), v44: V('bus', { pitch: 1.1, cut: 2500, gain: .9, red: 2400, gears: 6 }),
  v45: V('pickup_old', { pitch: .92, cut: 2600, gain: .95, red: 4200, gears: 4 }), v46: V('semi', { pitch: .9, cut: 3600, gain: 1.25, red: 2000, gears: 10 }),
  v47: V('semi', { pitch: 1.0, cut: 3000, gain: 1.15, red: 2000, gears: 10 }), v48: V('semi', { pitch: 1.08, cut: 2300, gain: 1, red: 1900, gears: 10 }),
  v54: V('diesel_pickup', { pitch: .84, cut: 3000, gain: 1.05, red: 2700, gears: 5 }), v55: V('bus', { cut: 3000, red: 2300, gears: 6 }),
  v56: V('bus', { pitch: 1.07, cut: 2000, gain: .85, red: 2200, gears: 8 }), v57: V('diesel_pickup', { pitch: 1.06, cut: 3000, gain: .9, red: 3300, gears: 4 }),
  v58: V('van', { pitch: .97, cut: 3000, gain: .85, red: 4000, gears: 6 }), v59: V('semi', { pitch: .95, cut: 3200, gain: 1.2, red: 2100, gears: 6 }),
  v61: V('v8_classic', { pitch: .74, cut: 7000, gain: 1.3, red: 5200, gears: 3 }), v62: V('car4_old', { pitch: 1.75, cut: 5200, gain: .65, red: 7000, gears: 2 }), v64: V('super', { pitch: .96, cut: 9500, gain: 1.15, red: 8200, gears: 7 }), v65: V('super', { pitch: 1.1, cut: 8000, gain: 1, red: 8200, gears: 7 }),
  v66: V('gt', { pitch: 1.0, cut: 9000, gain: 1.1, red: 8400, gears: 7 }), v67: V('v8_modern', { pitch: .95, cut: 1700, gain: .65, gears: 6 }), v68: V('v8_modern', { pitch: .92, cut: 2000, gain: .7, gears: 8 }), v63: V('van', { pitch: 1.05, cut: 2600, gain: .75, red: 3800, gears: 4 }),
  b01: V('boat', { pitch: 1.35, cut: 4200, gain: .8, red: 3900, boat: 1 }), b02: V('boat', { pitch: 1.6, cut: 5600, gain: .95, red: 4300, boat: 1 }),
  b03: V('boat', { pitch: .85, cut: 2600, gain: .8, red: 2700, boat: 1 }), b04: V('boat', { pitch: 1.05, cut: 2700, gain: .7, red: 2700, boat: 1 }),
  b05: V('boat', { pitch: 1.12, cut: 4000, red: 3400, boat: 1 }), b06: V('v8_classic', { pitch: .9, cut: 4200, gain: 1.05, red: 4600, boat: 1 }),
  b07: V('ship', { cut: 1600, gain: 1.2, red: 700, boat: 1 }), b08: V('boat', { pitch: 1, cut: 3400, red: 3200, boat: 1 }),
  b09: V('ship', { pitch: 1.25, cut: 1200, gain: .8, red: 700, boat: 1 }), b10: V('ship', { pitch: 1.12, cut: 1500, gain: .95, red: 700, boat: 1 }),
};
const HEAVY = new Set(['semi', 'bus', 'diesel_pickup', 'van']);
const OLD = new Set(['pickup_old', 'v8_classic', 'car4_old']);

/* Loaded right after the first tap; everything else loads the first time it is needed. */
const CORE = ['step.concrete', 'step.grass', 'step.dirt', 'step.wood', 'step.tile', 'ui.tap', 'ui.back', 'phone.open', 'phone.close', 'car.door.open', 'car.door.close',
  'door.open', 'door.close', 'item.pickup', 'item.putdown', 'ui.success', 'money.gain', 'crash.soft', 'horn.car', 'tires.asphalt', 'tires.skid.loop', 'clouds.clear', 'job.start', 'job.done'];
const SURFACE_STEP = { asphalt: 'concrete', road: 'concrete', mud: 'dirt' };
const LONG = 5; // seconds: longer sounds may be dropped from memory when unused

export class GameAudio {
  constructor({ base = './audio/', session = 'ambient', randomLife = true } = {}) {
    Object.assign(this, { base, session, randomLife, ctx: null, m: { sounds: {}, engines: {}, music: {} }, bufs: new Map(), loading: new Map(), last: new Map(), beds: new Map(), engines: new Set(), voices: 0 });
    this.vol = { master: .9, sfx: 1, ambient: .8, music: .5 }; this.quality = 'med'; this.hold = false;
    this.l = { x: 0, y: 0, zoom: 1, indoors: false, inVehicle: false }; this.env = { time: 'day', rain: 0, wind: .3, coast: 0, harbor: 0, city: 0, nature: 0, roof: null };
    this.life = { t: 6, thunder: 8, ting: 0 }; this.mus = { state: null, idx: {}, wait: 0, cur: null }; this.now = 0;
    this.ready = fetch(base + 'manifest.json').then(r => r.json()).then(m => { this.m = m; }).catch(() => {});
  }

  /* ---------- start, pause, settings ---------- */
  /** Call inside a tap or key press. Safe to call again on every tap. */
  unlock() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
      try { if (navigator.audioSession) navigator.audioSession.type = this.session; } catch (e) { /* not supported */ }
      const c = this.ctx = new AC({ latencyHint: 'interactive' });
      const comp = this.comp = c.createDynamicsCompressor(); comp.threshold.value = -14; comp.knee.value = 14; comp.ratio.value = 4; comp.attack.value = .004; comp.release.value = .2;
      this.g = {}; this.g.master = c.createGain(); this.g.master.connect(comp); comp.connect(c.destination);
      for (const k of ['sfx', 'ambient', 'music']) { this.g[k] = c.createGain(); this.g[k].connect(this.g.master); }
      this.out = c.createBiquadFilter(); this.out.type = 'lowpass'; this.out.frequency.value = 20000; this.out.connect(this.g.ambient); // outdoor sounds, muffled when indoors
      this._vols();
      const s = c.createBufferSource(); s.buffer = c.createBuffer(1, 1, 22050); s.connect(c.destination); s.start();
      this.players = [0, 1].map(() => { const el = new Audio(); el.preload = 'auto'; el.playsInline = true; const n = c.createMediaElementSource(el), g = c.createGain(); g.gain.value = 0; n.connect(g); g.connect(this.g.music); return { el, g, name: null }; });
      // a tap also unlocks both music players on iPhone
      for (const p of this.players) { p.el.src = SILENCE; const r = p.el.play(); if (r) r.catch(() => {}); }
      document.addEventListener('visibilitychange', () => { if (document.hidden) this._pause(); else if (!this.hold) this._resume(); });
      this.ready.then(() => { this.preload(CORE); if (this.mus.state) this._music(true); });
    } else if (!this.hold && this.ctx.state !== 'running') this._resume();
  }
  get unlocked() { return !!this.ctx && this.ctx.state === 'running'; }
  suspend() { this.hold = true; this._pause(); }
  resume() { this.hold = false; this._resume(); }
  _pause() { if (!this.ctx) return; this.ctx.suspend(); for (const p of this.players) { p.was = !p.el.paused; p.el.pause(); } }
  _resume() { if (!this.ctx) return; this.ctx.resume().catch(() => {}); for (const p of this.players) if (p.was) { p.was = false; p.el.play().catch(() => {}); } }
  setVolume(k, v) { this.vol[k] = clamp(v, 0, 1); this._vols(); }
  /** 'low' has fewer sounds at once and no background layers; 'ultra' has the most. */
  setQuality(q) { this.quality = q; }
  _vols() { if (!this.ctx) return; for (const k in this.g) this.g[k].gain.setTargetAtTime(this.vol[k] ** 1.5, this.ctx.currentTime, .05); }
  get _lim() { return { low: { v: 14, e: 3 }, med: { v: 26, e: 6 }, high: { v: 36, e: 9 }, ultra: { v: 48, e: 14 } }[this.quality] || { v: 26, e: 6 }; }

  /* ---------- loading ---------- */
  preload(names) { return this.ready.then(() => Promise.all(names.flatMap(n => (this.m.sounds[n]?.files || []).map(f => this._load(f))))); }
  _load(f) {
    const b = this.bufs.get(f); if (b) { b.t = this.now; return Promise.resolve(b.b); }
    if (this.loading.has(f)) return this.loading.get(f);
    const p = fetch(this.base + f).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(a => new Promise((ok, no) => this.ctx.decodeAudioData(a, ok, no)))
      .then(d => { this.bufs.set(f, { b: d, t: this.now, long: d.duration > LONG }); this.loading.delete(f); return d; }).catch(() => { setTimeout(() => this.loading.delete(f), 5000); return null; });
    this.loading.set(f, p); return p;
  }
  _tidy() { for (const [f, b] of this.bufs) if (b.long && !b.use && this.now - b.t > 40) this.bufs.delete(f); }

  /* ---------- position ---------- */
  _place(x, y, r) {
    const dx = x - this.l.x, dy = y - this.l.y, d = Math.hypot(dx, dy), near = Math.max(2, r * .35);
    const g = d < near ? 1 : Math.pow(near / d, 1.15) * clamp(1 - (d - near) / (r * 3.2), 0, 1);
    const width = Math.max(7, 16 / (this.l.zoom || 1)); return { g, d, pan: clamp(dx / (Math.abs(dx) + width) * 1.15, -.85, .85) };
  }
  _chain(dest, gain, pan = 0, cut = 0) {
    const c = this.ctx, g = c.createGain(); g.gain.value = gain; let tail = g, f = null, p = null;
    if (cut) { f = c.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = cut; tail.connect(f); tail = f; }
    if (c.createStereoPanner) { p = c.createStereoPanner(); p.pan.value = pan; tail.connect(p); tail = p; }
    tail.connect(dest); return { g, f, p, tail };
  }

  /* ---------- single sounds ---------- */
  /** play('door.open', {x, y, volume, pitch, wait}). Returns {stop(), set({x,y,volume})}; sounds that loop play until stop(). */
  play(name, o = {}) {
    const s = this.m.sounds[name], h = { on: true, stop(t = .12) { h.on = false; h._stop?.(t); }, set(n) { Object.assign(o, n); h._set?.(); } };
    if (!s || !this.ctx || this.ctx.state === 'closed' || !s.files.length) return h;
    const t0 = performance.now(), prev = this.last.get(name);
    if (prev && !s.loop && t0 - prev.t < 45) return h;
    if (!s.loop && this.voices >= this._lim.v) return h;
    let i = (Math.random() * s.files.length) | 0; if (s.files.length > 1 && prev && i === prev.i) i = (i + 1) % s.files.length;
    this.last.set(name, { t: t0, i });
    const pos = o.x != null && s.r > 0; if (pos && !s.loop && this._place(o.x, o.y, s.r).g < .012) return h;
    this._load(s.files[i]).then(b => {
      if (!b || !h.on || (!s.loop && performance.now() - t0 > 600)) return;
      const c = this.ctx, src = c.createBufferSource(); src.buffer = b;
      const melodic = /^(ui|phone|job|level|money\.gain|piano|clouds|hint|siren|reverse|tv|amb)/.test(name);
      src.playbackRate.value = (o.pitch || 1) * (melodic || s.loop ? 1 : .94 + Math.random() * .12);
      const vary = melodic || s.loop ? 1 : .82 + Math.random() * .25, lv = () => { const p = pos ? this._place(o.x, o.y, s.r) : { g: 1, d: 0, pan: 0 }; return { g: s.vol * (o.volume ?? 1) * vary * p.g, pan: p.pan, cut: clamp(19000 * Math.exp(-p.d / (s.r * 1.6 + 1)), 900, 19000) }; };
      const a = lv(), n = this._chain(this.g.sfx, s.loop ? 0 : a.g, a.pan, pos ? a.cut : 0); src.connect(n.g);
      if (s.loop) { src.loop = true; src.loopStart = s.loop[0]; src.loopEnd = s.loop[1]; src.start(0, s.loop[0] + Math.random() * (s.loop[1] - s.loop[0]) * (/^(siren|reverse|car\.blinker)/.test(name) ? 0 : 1)); n.g.gain.setTargetAtTime(a.g, c.currentTime, .06); const e = this.bufs.get(s.files[i]); if (e) e.use = (e.use || 0) + 1; h._e = e; } else { src.start(); this.voices++; }
      h._stop = t => { n.g.gain.cancelScheduledValues(c.currentTime); n.g.gain.setTargetAtTime(0, c.currentTime, t / 3); try { src.stop(c.currentTime + t * 1.6); } catch (e) { /* ended */ } };
      h._set = () => { const q = lv(), t = c.currentTime; n.g.gain.setTargetAtTime(q.g, t, .06); n.p?.pan.setTargetAtTime(q.pan, t, .06); n.f?.frequency.setTargetAtTime(q.cut, t, .06); };
      if (s.loop && pos) { (this.tracked ||= new Set()).add(h); }
      src.onended = () => { n.tail.disconnect(); if (!s.loop) this.voices--; else { if (h._e) { h._e.use--; h._e.t = this.now; } this.tracked?.delete(h); } h.on = false; };
    });
    return h;
  }
  /** One footfall. */
  step({ x, y, surface = 'concrete', running = false, volume = 1 } = {}) {
    let s = SURFACE_STEP[surface] || surface; if (!this.m.sounds['step.' + s]) s = 'concrete';
    this.play('step.' + s, { x, y, volume: volume * (running ? 1.25 : .85), pitch: running ? 1.06 : 1 });
  }

  /* ---------- engines, tires ---------- */
  engine(id) { const e = new Engine(this, id); this.engines.add(e); return e; }
  /** Starter sound for a vehicle, matched to its engine. */
  startEngine(id, o = {}) { const f = (VEHICLES[id] || VEHICLES.v16).fam; return this.play(HEAVY.has(f) ? 'car.start.diesel' : OLD.has(f) ? 'car.start.old' : 'car.start.gas', o); }
  horn(id, o = {}) { const v = VEHICLES[id] || VEHICLES.v16; return this.play(v.fam === 'ship' ? 'horn.ship' : /^(semi|bus)$/.test(v.fam) ? 'horn.truck' : 'horn.car', { pitch: .92 + ((parseInt(id.slice(1)) || 0) * 7 % 17) / 100, ...o }); }

  /* ---------- background ---------- */
  ambient(o) { Object.assign(this.env, o); }
  _bed(name, level, dt, inside) {
    level *= this.env.level ?? 1; // 0 = no surroundings at all, for menus and minigames
    let b = this.beds.get(name); const s = this.m.sounds[name]; if (!s) return;
    if (this.quality === 'low' && !/^rain/.test(name)) level = 0;
    if (level < .01 && !b) return;
    if (!b) { b = { v: 0, h: null }; this.beds.set(name, b); }
    b.v = smooth(b.v, level, dt, level > b.v ? 1.6 : 2.2);
    if (!b.src && !b.load && level > .01) {
      b.load = true; const f = s.files[0];
      this._load(f).then(d => { b.load = false; if (!d || b.src) return; const c = this.ctx; b.src = c.createBufferSource(); b.src.buffer = d; b.src.loop = true; b.src.loopStart = s.loop[0]; b.src.loopEnd = s.loop[1]; b.n = c.createGain(); b.n.gain.value = 0; b.src.connect(b.n); b.n.connect(inside ? this.g.ambient : this.out); b.src.start(0, s.loop[0] + Math.random() * (s.loop[1] - s.loop[0])); b.e = this.bufs.get(f); if (b.e) b.e.use = 1; });
    }
    if (b.src) { b.n.gain.setTargetAtTime(b.v * s.vol * 1.7, this.ctx.currentTime, .1); if (level < .01 && b.v < .004) { b.src.stop(); b.n.disconnect(); if (b.e) { b.e.use = 0; b.e.t = this.now; } this.beds.delete(name); } }
  }
  _beds(dt) {
    const e = this.env, ins = this.l.indoors, day = e.time === 'day' ? 1 : e.time === 'night' ? 0 : .55, dry = 1 - clamp(e.rain * 1.6, 0, 1), roof = ins ? e.roof || 'house' : e.roof;
    const c = this.ctx.currentTime, veh = this.l.inVehicle ? .55 : 1;
    this.out.frequency.setTargetAtTime(ins ? 750 : this.l.inVehicle ? 4200 : 20000, c, .25); const o = ins ? .5 : veh;
    this._bed('amb.day.birds', e.nature * day * dry * o, dt); this._bed('amb.garden.birds', (1 - e.nature) * (1 - e.coast) * .45 * day * dry * o, dt);
    this._bed('amb.night.crickets', clamp(e.nature + .35 - e.city * .3, 0, 1) * (1 - day) * dry * o, dt);
    this._bed('amb.city', e.city * (.55 + .45 * day) * o, dt); this._bed('amb.city.busy', clamp(e.city - .55, 0, 1) * 1.6 * (.35 + .65 * day) * o, dt);
    this._bed('amb.waves', e.coast * o, dt); this._bed('amb.waves.near', clamp(e.coast - .7, 0, 1) * 2.6 * o, dt);
    this._bed('amb.harbor', (e.harbor || 0) * o, dt);
    this._bed('amb.leaves', e.nature * (.25 + e.wind * .75) * o, dt); this._bed('amb.wind', clamp(e.wind - .2, 0, 1) * o, dt); this._bed('wind.fast', clamp(e.wind - .65, 0, 1) * 2 * o, dt);
    const open = ins || this.l.inVehicle ? .35 : 1;
    this._bed('rain.light', clamp(e.rain * 2.2, 0, 1) * (1 - clamp(e.rain - .55, 0, 1)) * open, dt); this._bed('rain.heavy', clamp(e.rain - .4, 0, 1) * 1.6 * open, dt);
    const r = clamp(e.rain * 1.5, 0, 1);
    this._bed('rain.roof', ins && roof === 'house' ? r : 0, dt, true); this._bed('rain.metal', roof === 'metal' && !this.l.inVehicle ? r : 0, dt, true); this._bed('rain.car', this.l.inVehicle ? r * .9 : 0, dt, true);
  }
  _lifeSounds(dt) { // sounds that happen by themselves, never on a fixed beat
    const e = this.env, L = this.life; if (!this.randomLife || this.quality === 'low') return;
    const at = r => { const a = Math.random() * 6.283; return { x: this.l.x + Math.cos(a) * r, y: this.l.y + Math.sin(a) * r }; }, q = this.l.indoors ? .35 : this.l.inVehicle ? .5 : 1;
    if ((L.t -= dt) < 0) {
      L.t = 7 + Math.random() * 14; const o = [], day = e.time !== 'night';
      if (e.coast > .25 && day && e.rain < .4) o.push('seagull', 'seagull', 'seagull'); if (e.nature > .3 && day) o.push('crow'); if (e.city < .6) o.push('dog.bark'); if (day && e.rain < .3) o.push('plane'); o.push(null);
      const n = pick(o); if (n) this.play(n, { ...at(n === 'plane' ? 60 : 45 + Math.random() * 40), volume: q * (n === 'plane' ? .5 : .8) });
    }
    if (e.rain > .65 && (L.thunder -= dt) < 0) { L.thunder = 14 + Math.random() * 30; this.play(Math.random() < .25 && e.rain > .85 ? 'thunder.near' : 'thunder.far', { volume: q * (.6 + Math.random() * .4) }); }
    if (e.rain > .1 && (e.roof === 'metal' || this.l.inVehicle) && (L.ting -= dt) < 0) { L.ting = .15 + Math.random() * .9 / (e.rain + .2); this.play('rain.ting', { ...at(2 + Math.random() * 5), volume: .25 + Math.random() * .5 }); }
  }

  /* ---------- music ---------- */
  /** Music for a situation: menu, explore_day, night, drive, fast, shop, beach, rain, job, emergency, rich, home, or null for none. */
  music(state) { if (state === this.mus.state) return; this.mus.state = state; this.mus.since = this.now; if (this.ctx) this._music(!this.mus.cur || state === 'menu' || state === 'emergency'); }
  _music(go) {
    const M = this.mus; if (!go) { M.pending = 2.5; return; } M.pending = 0;
    const list = this.m.music[M.state] || []; const old = M.cur; if (old) { this._fade(old, 0, 1.1); setTimeout(() => { if (M.cur !== old) old.el.pause(); }, 4200); } M.cur = null;
    if (!list.length) return; const i = M.idx[M.state] = ((M.idx[M.state] ?? (Math.random() * list.length | 0) - 1) + 1) % list.length, t = list[i], p = this.players.find(q => q !== old);
    p.name = t.title; p.el.src = this.base + t.file; p.el.onended = () => { if (M.cur === p) { M.cur = null; M.wait = M.state === 'menu' ? 2 : 14 + Math.random() * 20; } };
    M.cur = p; p.g.gain.cancelScheduledValues(this.ctx.currentTime); p.g.gain.setValueAtTime(0, this.ctx.currentTime); const r = p.el.play(); if (r) r.catch(() => { M.wait = 3; if (M.cur === p) M.cur = null; }); this._fade(p, t.vol ?? 1, .9);
  }
  _fade(p, v, t) { p.g.gain.setTargetAtTime(v, this.ctx.currentTime, t); }
  get track() { return this.mus.cur?.name || null; }

  /* ---------- every frame ---------- */
  update(dt, l) {
    if (l) Object.assign(this.l, l); if (!this.ctx || this.ctx.state !== 'running') return; dt = Math.min(dt || .016, .25); this.now += dt;
    const E = [...this.engines]; for (const e of E) e._rank = e.o.mine ? -1 : Math.hypot(e.o.x - this.l.x, e.o.y - this.l.y); E.sort((a, b) => a._rank - b._rank); E.forEach((e, i) => e._tick(dt, i < this._lim.e && e._rank < 95));
    if ((this._bt = (this._bt || 0) + dt) > .1) { this._beds(this._bt); this._lifeSounds(this._bt); this.tracked?.forEach(h => h._set()); this._bt = 0; if ((this._tt = (this._tt || 0) + 1) % 50 === 0) this._tidy(); }
    const M = this.mus; if (M.pending > 0 && (M.pending -= dt) <= 0) this._music(true); else if (!M.cur && M.state && !M.pending && (M.wait -= dt) <= 0) this._music(true);
  }
}

class Engine {
  constructor(a, id) { this.a = a; this.id = id; this.p = VEHICLES[id] || VEHICLES.v16; this.o = { x: 0, y: 0, speed: 0, throttle: 0, surface: 'asphalt', slip: 0, wet: 0, on: true, mine: false }; this.rpm = 700; this.th = 0; this.gear = 1; this.v = 0; this.sh = 0; }
  /** speed in meters per second, throttle 0..1, slip 0..1, wet 0..1, mine: true for the vehicle the player is in. */
  set(o) { Object.assign(this.o, o); }
  stop() { this.a.engines.delete(this); this._free(.25); }
  _free(t = .4) { const n = this.n; if (!n) return; this.n = null; const c = this.a.ctx.currentTime; n.mix.g.gain.setTargetAtTime(0, c, t / 3); for (const s of n.src) { try { s.stop(c + t * 2); } catch (e) { /* not started */ } } n.files.forEach(b => { if (b) { b.use--; b.t = this.a.now; } }); setTimeout(() => n.mix.tail.disconnect(), t * 2500); }
  _loop(buf, loop, dest, e) { const c = this.a.ctx, s = c.createBufferSource(), g = c.createGain(); s.buffer = buf; s.loop = true; s.loopStart = loop[0]; s.loopEnd = loop[1]; g.gain.value = 0; s.connect(g); g.connect(dest); s.start(0, loop[0] + Math.random() * (loop[1] - loop[0])); this.n.src.push(s); if (e) { e.use = (e.use || 0) + 1; this.n.files.push(e); } return { s, g }; }
  _make() {
    const a = this.a, L = a.m.engines[this.p.fam]; if (!L || this.busy) return; this.busy = true;
    Promise.all(L.map(l => a._load(l.file))).then(B => {
      this.busy = false; if (this.n || !a.engines.has(this) || B.some(b => !b)) return;
      const mix = a._chain(a.g.sfx, 0, 0), tone = a.ctx.createBiquadFilter(); tone.type = 'lowpass'; tone.Q.value = .5; tone.frequency.value = 1200; tone.connect(mix.g);
      this.n = { mix, tone, src: [], files: [], lay: [], roll: {} }; this.n.lay = L.map((l, i) => ({ rpm: l.rpm, ...this._loop(B[i], l.loop, tone, a.bufs.get(l.file)) }));
    });
  }
  _roll(name, level, rate) {
    const a = this.a, n = this.n, s = a.m.sounds[name]; if (!s) return; let r = n.roll[name];
    if (!r) { if (level < .02) return; r = n.roll[name] = {}; a._load(s.files[0]).then(b => { if (b && this.n === n) Object.assign(r, this._loop(b, s.loop, n.mix.g, a.bufs.get(s.files[0]))); }); }
    if (r.g) { const t = a.ctx.currentTime; r.g.gain.setTargetAtTime(level * s.vol, t, .07); r.s.playbackRate.setTargetAtTime(rate, t, .1); }
  }
  _tick(dt, near) {
    const o = this.o, p = this.p, a = this.a, v = Math.abs(o.speed), idle = a.m.engines[p.fam]?.[0].rpm || 700;
    this.th = smooth(this.th, o.on ? clamp(o.throttle, 0, 1) : 0, dt, .09); this.v = smooth(this.v, v, dt, .08); let to;
    if (o.rpm) to = o.rpm;
    else if (p.boat) to = idle + (p.red - idle) * clamp(v / 22 * .6 + this.th * .4, 0, 1);
    else { // automatic gears: each one covers a wider range of speeds
      const top = p.red < 3600 ? 32 : p.red > 6500 ? 78 : 55, up = g => top * Math.pow(g / p.gears, 1.25), at = (p.auto ? .42 : .5) + (p.auto ? .42 : .38) * this.th; this.sh -= dt; // auto: an old automatic gearbox, which slips a little and shifts softly
      if (this.sh <= 0) { if (this.gear < p.gears && v > up(this.gear) * at) { this.gear++; this.sh = .45; } else if (this.gear > 1 && v < up(this.gear - 1) * at * .72) { this.gear--; this.sh = .4; } }
      to = Math.max(idle * (1 + this.th * .5), p.red * clamp(v / up(this.gear), 0, 1.02)); if (p.auto) to = Math.max(to, idle + this.th * 1250); if (o.slip > .4 && this.th > .5) to = Math.max(to, p.red * .7);
    }
    this.rpm = smooth(this.rpm, o.on ? to : idle * .4, dt, to > this.rpm ? (p.auto ? .3 : .16) : p.auto ? .38 : .22);
    if (!near) { if (this.n) this._free(); return; } if (!this.n) { this._make(); return; }
    const n = this.n, t = a.ctx.currentTime, pl = o.mine ? { g: 1, d: 0, pan: 0 } : a._place(o.x, o.y, o.r || 26), inside = a.l.indoors ? .3 : a.l.inVehicle && !o.mine ? .55 : 1;
    n.mix.g.gain.setTargetAtTime(pl.g * inside, t, .06); n.mix.p?.pan.setTargetAtTime(pl.pan, t, .06);
    const wob = 1 + Math.sin(a.now * 7.3 + this.th * 3) * .004, r = this.rpm * wob, k = clamp((this.rpm - idle) / (p.red - idle), 0, 1), loud = (o.on ? 1 : 0) * p.gain * (.24 + .3 * k + .34 * this.th) * (o.mine ? .62 : .85 * (o.vol ?? 1));
    const L = n.lay; for (let i = 0; i < L.length; i++) { // blend the two recordings closest to this engine speed
      const lo = L[i - 1]?.rpm, hi = L[i + 1]?.rpm, q = L[i].rpm, R = Math.log(r); let w = 1;
      if (lo && r < q) w = clamp((R - Math.log(lo)) / (Math.log(q) - Math.log(lo)), 0, 1); if (hi && r > q) w = clamp(1 - (R - Math.log(q)) / (Math.log(hi) - Math.log(q)), 0, 1);
      L[i].g.gain.setTargetAtTime(Math.sqrt(w) * loud, t, .05); L[i].s.playbackRate.setTargetAtTime(clamp(r / q * p.pitch, .35, 3.6), t, .04);
    }
    n.tone.frequency.setTargetAtTime(clamp((500 + p.cut * (.22 + .4 * k + .38 * this.th)) * Math.exp(-pl.d / 70), 250, 12000), t, .07);
    if (p.boat) { this._roll('boat.wake', clamp(this.v / 14, 0, 1), .85 + this.v / 60); return; }
    const S = o.surface, f = clamp(this.v / 26, 0, 1), roll = Math.pow(f, .8), rate = .72 + f * .55, wet = clamp(o.wet || 0, 0, 1), hard = !/gravel|dirt|grass|sand|mud/.test(S);
    this._roll('tires.asphalt', hard ? roll * (1 - wet * .5) : 0, rate); this._roll('tires.wet', hard ? roll * wet : 0, rate); this._roll('tires.gravel', S === 'gravel' ? clamp(this.v / 11, 0, 1) * .85 : 0, .85 + f * .3);
    this._roll('tires.dirt', !hard && S !== 'gravel' ? clamp(this.v / 13, 0, 1) : 0, .8 + f * .35); this._roll('tires.skid.loop', hard && !wet ? clamp((o.slip - .25) * 1.5, 0, 1) * clamp(this.v / 4 + this.th * .5, 0, 1) : 0, .9 + clamp(o.slip, 0, 1) * .16);
  }
}
const SILENCE = 'data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQIAAAAAAA==';
export default GameAudio;
