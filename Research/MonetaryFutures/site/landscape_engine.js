/* Landscape v3 engine (REQ-024, design from REQ-023). Inlined into site/index.html by tools/build_site.py.
   Hero: a pixel desktop in the owner's retro taste, with original art and original labels, and the view toggle.
   Reader: the 2026 Q4 story in three views (government, business, retail) on the same twelve themes, over a live pond.
   The pond is optional: "still water" and a plain page always work. */
(function landscapeV3() {
  "use strict";
  const DATA = (typeof LANDSCAPE === "object" && LANDSCAPE && LANDSCAPE.version === 3) ? LANDSCAPE : null;
  const view = document.getElementById("view-landscape");
  if (!DATA || !view) return;
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const FINE = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const getK = (k, d) => { try { return localStorage.getItem(k) || d; } catch (e) { return d; } };
  const setK = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } };
  const $ = id => document.getElementById(id);
  const mk = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const PX = Math.max(1, Math.round(window.devicePixelRatio || 1));
  const hash = (x, y) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); };
  const rng = seed => { let s = (seed >>> 0) || 1; return () => (s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296; };

  /* ---------- pixel font (5 by 7, drawn for this page) ---------- */
  const FONT = {};
  (() => {
    const s = "AehhvhhhBuhhuhhuCehgggheDuhhhhhuEvgguggvFvggugggGehgnhhfHhhhvhhhIe44444eJ72222icKhikokihLggggggvMhrllhhhNhhpljhhOehhhhhePuhhugggQehhhlidRuhhukihSfgge11uTv444444UhhhhhheVhhhhha4WhhhlllaXhha4ahhYhha4444Zv1248gv0ehjlphe14c4444e2eh1248v3u11e11u426aiv225vgu11he668guhhe7v1248888ehhehhe9ehhf12c.00000cc,0000c48:0cc0cc0\u00b7000cc00-000e000!4444404?eh12404'4480000/11248gg\u25b88cefec8%pp248jj+044v440 0000000";
    const B = "0123456789abcdefghijklmnopqrstuv";
    for (let i = 0; i + 8 <= s.length; i += 8) FONT[s[i]] = Array.from(s.slice(i + 1, i + 8), c => B.indexOf(c));
  })();
  function glyphs(ctx, str, x, y, s, color) {
    let cx = x;
    for (const ch of String(str).toUpperCase()) {
      const g = FONT[ch] || FONT["?"];
      for (let r = 0; r < 7; r++) for (let c = 0; c < 5; c++) {
        if (!(g[r] & (16 >> c))) continue;
        ctx.fillStyle = typeof color === "function" ? color(r, c, cx + c * s, y + r * s) : color;
        ctx.fillRect(cx + c * s, y + r * s, s, s);
      }
      cx += 6 * s;
    }
  }
  // s may be fractional (1.5): each font pixel is rounded to whole device pixels so the letters stay crisp
  function label(str, s, color, shadow) {
    const d = Math.max(1, Math.round(s * PX)), sh = shadow ? 1 : 0, w = (String(str).length * 6 - 1 + sh) * d, h = (7 + sh) * d;
    const c = mk("canvas", "lx-px"); c.width = w; c.height = h; c.style.width = w / PX + "px"; c.style.height = h / PX + "px"; c.setAttribute("aria-hidden", "true");
    const x = c.getContext("2d");
    if (shadow) glyphs(x, str, d, d, d, shadow);
    glyphs(x, str, 0, 0, d, color);
    return c;
  }
  const labelW = (str, s) => (String(str).length * 6 - 1) * Math.max(1, Math.round(s * PX)) / PX;

  /* ---------- dithered pixel art ---------- */
  const C = { ink: [13, 11, 31], deep: [20, 18, 106], cobalt: [35, 35, 184], violet: [90, 70, 230], peri: [154, 163, 255], pink: [255, 92, 173], paper: [239, 236, 248], green: [67, 214, 138], white: [252, 251, 255] };
  const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map(v => (v + 0.5) / 16);
  const pick = (ramp, v, x, y) => { v = v < 0 ? 0 : v > 1 ? 1 : v; const n = ramp.length - 1, t = v * n, i = Math.min(n - 1, t | 0); return (t - i) > BAY[(y & 3) * 4 + (x & 3)] ? ramp[i + 1] : ramp[i]; };
  class Art {
    constructor(w, h, key) { this.w = w; this.h = h; this.key = key; this.c = mk("canvas", "lx-art"); this.c.width = w; this.c.height = h; this.c.setAttribute("aria-hidden", "true"); this.x = this.c.getContext("2d"); this.img = this.x.createImageData(w, h); this.d = this.img.data; }
    px(x, y, c) { x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= this.w || y >= this.h) return; const o = (y * this.w + x) * 4, d = this.d; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255; }
    field(f, ramp) { const w = this.w, h = this.h, d = this.d; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = pick(ramp, f(x, y), x, y), o = (y * w + x) * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255; } }
    line(x0, y0, x1, y1, c) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1) | 0; for (let k = 0; k <= n; k++) this.px(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, c); }
    star(x, y, r, c) { this.px(x, y, c); for (let k = 1; k <= r; k++) { this.px(x + k, y, c); this.px(x - k, y, c); this.px(x, y + k, c); this.px(x, y - k, c); } }
    draw(t) { (ARTS[this.key] || ARTS.pond)(this, t); this.x.putImageData(this.img, 0, 0); }
  }
  const ARTS = {
    pond(a, t) {
      const c1x = a.w * .32, c1y = a.h * .45, c2x = a.w * .72, c2y = a.h * .62;
      a.field((x, y) => { const d1 = Math.hypot(x - c1x, y - c1y), d2 = Math.hypot(x - c2x, y - c2y); return .4 + .34 * Math.sin(d1 * .8 - t * 3) * Math.exp(-d1 * .035) + .3 * Math.sin(d2 * .9 - t * 2.4) * Math.exp(-d2 * .045); }, [C.paper, C.peri, C.cobalt]);
      const fx = ((t * 9) % (a.w + 24)) - 12, fy = a.h * .28 + Math.sin(t * 1.3) * 3;
      for (let i = 0; i < 8; i++) for (let j = -1; j <= 1; j++) if (i > 0 && i < 6 || j === 0) a.px(fx - i, fy + j, i < 3 ? C.white : C.pink);
      a.px(fx - 7, fy - 1, C.pink); a.px(fx - 7, fy + 1, C.pink); a.px(fx - 1, fy - 1, C.ink);
    },
    energy(a, t) {
      a.field((x, y) => (x % 8 === 0 || y % 8 === 0) ? .5 : 0, [C.ink, C.deep]);
      const mid = a.h * .44; let py = null;
      for (let x = 0; x < a.w; x++) {
        const y = mid + Math.sin(x * .32 + t * 5) * a.h * .22 * (.55 + .45 * Math.sin(x * .07 - t * 1.3));
        if (py !== null) a.line(x - 1, py, x, y, C.pink);
        a.px(x, y - 1, C.peri); py = y;
      }
      for (let x = 2; x < a.w - 2; x += 4) { const bh = 2 + ((Math.sin(x * 1.7 + t * 6) + 1) * .5 * a.h * .2) | 0; for (let k = 0; k < bh; k++) { a.px(x, a.h - 2 - k, C.green); a.px(x + 1, a.h - 2 - k, C.green); } }
    },
    stairs(a, t) {
      a.field((x, y) => y / a.h * .95, [C.cobalt, C.violet]);
      const steps = 7, sw = a.w / steps, rise = a.h * .78 / steps;
      for (let s = 0; s < steps; s++) { const top = Math.round(a.h - (s + 1) * rise); for (let x = Math.round(s * sw); x < Math.round((s + 1) * sw); x++) for (let y = top; y < a.h; y++) a.px(x, y, ((x >> 1) + (y >> 1)) & 1 ? C.ink : C.paper); }
      const pos = (t * .7) % steps, s = pos | 0, cx = s * sw + sw * .5, cy = a.h - (s + 1) * rise - 3;
      for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) a.px(cx + i, cy - j, C.pink);
      if ((t * 2 | 0) & 1) for (let k = 0; k < 5; k++) a.px(a.w - 8 + k, 3, C.pink);
    },
    flow(a, t) { a.field((x, y) => .5 + .5 * Math.sin((y + Math.sin(x * .12 + t * 1.6) * 5 + Math.sin(x * .05 - t * .8) * 7) * .85), [C.ink, C.ink, C.paper, C.paper]); },
    diamond(a, t) {
      a.field((x, y) => .2 + y / a.h * .45, [C.deep, C.cobalt, C.violet]);
      const cx = a.w / 2, cy = a.h / 2 + 2, rw = a.w * .3, rh = a.h * .4, ramp = [C.violet, C.peri, C.paper, C.white], sh = [.62, .4, .96, .8];
      for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) {
        const u = (x - cx) / rw, v = (y - cy) / rh;
        if (Math.abs(u) + Math.abs(v) > 1 || v < -.62) continue;
        const f = (u < 0 ? 0 : 1) + (v < -.3 ? 2 : 0);
        a.px(x, y, pick(ramp, sh[f] + .1 * Math.sin(t * 2.2 + u * 3 + v * 2), x, y));
      }
      a.star(Math.round(cx + rw * .55), Math.round(cy - rh * .7), 1 + ((Math.sin(t * 3) + 1) * 1.4 | 0), C.pink);
      a.star(5, 5, 1 + ((t * 2 | 0) % 2), C.paper);
    },
    wave(a, t) {
      a.field((x, y) => (x % 4 === 0 && y % 4 === 0) ? .9 : 0, [C.cobalt, C.peri]);
      const y0 = Math.round(a.h * .58); a.line(0, y0, a.w, y0, C.paper);
      const off = (t * 10) % 16;
      for (let k = -1; k < a.w / 16 + 1; k++) { const x = Math.round(k * 16 + off); for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) a.px(x + i, y0 - 4 + j, (i === 0 || j === 0 || i === 8 || j === 8) ? C.ink : (k & 1 ? C.pink : C.paper)); }
      for (let x = 0; x < a.w; x++) a.px(x, a.h * .22 + Math.sin(x * .4 + t * 4) * 3, C.paper);
    },
    mountains(a, t) {
      a.field((x, y) => y / a.h, [C.pink, C.violet, C.cobalt]);
      const r = rng(7); let x = 0;
      while (x < a.w) {
        const bw = 5 + (r() * 9 | 0), bh = 6 + (r() * a.h * .45 | 0);
        for (let i = 0; i < bw; i++) for (let j = 0; j < bh; j++) a.px(x + i, a.h - 1 - j, (i === 0 || j === bh - 1) ? C.deep : C.ink);
        if (r() < .55) { const cx = x + 1 + (r() * Math.max(1, bw - 2) | 0); for (let j = 0; j < 5; j++) a.px(cx, a.h - 1 - bh - j, C.ink); for (let p = 0; p < 4; p++) { const ph = (t * .8 + p * .25 + cx * .13) % 1; a.px(cx + Math.sin(ph * 6 + p) * 2, a.h - 1 - bh - 5 - ph * a.h * .4, C.paper); } }
        x += bw + 1;
      }
    },
    rings(a, t) {
      a.field(() => 0, [C.deep, C.deep]);
      const cx = a.w / 2, cy = a.h / 2;
      for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) {
        const dx = x - cx, dy = (y - cy) * 1.15, r = Math.hypot(dx, dy), band = Math.floor(r / 4);
        if (band < 1 || band > 8 || r % 4 > 1.6) continue;
        const spin = band % 2 ? t * (.6 + band * .1) : -t * (.5 + band * .08);
        if (Math.sin(Math.atan2(dy, dx) * (2 + band % 3) + spin) > .15) a.px(x, y, band % 3 === 0 ? C.pink : C.peri);
      }
      for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) a.px(cx + i, cy + j, (Math.abs(i) === 2 || Math.abs(j) === 2) ? C.paper : C.ink);
    },
    bloom(a, t) {
      a.field((x, y) => .14 + .12 * Math.sin(x * .2) * Math.sin(y * .25), [C.paper, C.peri]);
      const cyc = (t * .16) % 1, f = cyc < .2 ? cyc / .2 : cyc < .65 ? 1 : cyc < .85 ? 1 - (cyc - .65) / .2 : 0, e = f * f * (3 - 2 * f);
      const r = rng(11), cx = a.w / 2, cy = a.h / 2, R = Math.min(a.w, a.h) * .46, n = 150;
      for (let i = 0; i < n; i++) { const th = i / n * Math.PI * 2, rr = Math.cos(5 * th) * R, fx = cx + rr * Math.cos(th), fy = cy + rr * Math.sin(th) * .8, sx = r() * a.w, sy = r() * a.h; a.px(sx + (fx - sx) * e, sy + (fy - sy) * e, i % 3 ? C.pink : C.violet); }
      a.px(cx, cy, C.ink);
    },
    planet(a, t) {
      a.field((x, y) => hash(x, y) > .975 ? 1 : 0, [C.deep, C.paper]);
      const cx = a.w * .45, cy = a.h * .5, R = a.h * .34, ramp = [C.cobalt, C.violet, C.peri];
      for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) { const dx = (x - cx) / R, dy = (y - cy) / R, d = dx * dx + dy * dy; if (d > 1) continue; a.px(x, y, pick(ramp, Math.max(0, -dx * .5 - dy * .5 + Math.sqrt(1 - d) * .6), x, y)); }
      for (let k = 0; k < 200; k++) { const th = k / 200 * Math.PI * 2, x = cx + Math.cos(th) * R * 1.8, y = cy + Math.sin(th) * R * .42, dx = (x - cx) / R, dy = (y - cy) / R; if (Math.sin(th) < 0 && dx * dx + dy * dy < 1) continue; a.px(x, y, C.pink); }
      a.px(cx + Math.cos(t * .9) * R * 2.3, cy + Math.sin(t * .9) * R * .75, C.paper);
    },
    earth(a, t) {
      a.field((x, y) => hash(x, y) > .965 ? 1 : 0, [C.ink, C.peri]);
      const R = a.w * 1.1, cx = a.w * .5, cy = a.h + R * .78;
      for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) {
        const d = Math.hypot(x - cx, y - cy); if (d > R + 1.5) continue;
        if (d > R) { a.px(x, y, C.peri); continue; }
        const land = Math.sin((x + t * 3) * .21) * Math.sin(y * .33 + x * .05) > .45;
        a.px(x, y, pick(land ? [C.green, C.cobalt, C.deep] : [C.peri, C.cobalt, C.deep], (R - d) / (a.h * .35), x, y));
      }
      const sx = (t * 7) % (a.w + 10) - 5; a.px(sx, 6, C.paper); a.px(sx - 1, 6, C.pink); a.px(sx + 1, 6, C.pink);
      a.star(Math.round(a.w * .8), 8, 1 + ((t * 1.5 | 0) % 3), C.paper);
    },
    target(a, t) {
      a.field((x, y) => (x % 5 === 0 && y % 5 === 0) ? .8 : 0, [C.paper, C.peri]);
      const cx = a.w * .38, cy = a.h / 2;
      for (const r of [4, 9, 14, 19]) for (let k = 0; k < 140; k++) { const th = k / 140 * Math.PI * 2; a.px(cx + Math.cos(th) * r, cy + Math.sin(th) * r, C.ink); }
      a.line(cx - 22, cy, cx + 22, cy, C.ink); a.line(cx, cy - 20, cx, cy + 20, C.ink);
      const ph = (t * .7) % 1, hx = cx + Math.cos(t * 1.3) * 6 * (1 - ph), hy = cy + Math.sin(t * 1.7) * 5 * (1 - ph);
      for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) a.px(hx + i, hy + j, C.pink);
      [.014, .22, .25].forEach((b, i) => { const bh = Math.max(1, b / .25 * a.h * .6) | 0, x = Math.round(a.w * .72 + i * 6); for (let k = 0; k < bh; k++) for (let q = 0; q < 4; q++) a.px(x + q, a.h - 4 - k, i === 0 ? C.green : i === 1 ? C.violet : C.ink); });
    },
    stars(a, t) {
      a.field((x, y) => y / a.h * .6, [C.deep, C.cobalt]);
      const r = rng(5), pts = [];
      for (let i = 0; i < 7; i++) pts.push([3 + r() * (a.w - 6), 3 + r() * (a.h - 6), r() * 6]);
      pts.sort((p, q) => p[0] - q[0]);
      const upto = (t * .8) % (pts.length + 2);
      for (let i = 1; i < pts.length; i++) if (i <= upto) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i]; for (let k = 0; k <= 20; k += 2) a.px(x0 + (x1 - x0) * k / 20, y0 + (y1 - y0) * k / 20, C.peri); }
      for (const [x, y, ph] of pts) a.star(Math.round(x), Math.round(y), 1 + ((Math.sin(t * 2.4 + ph) + 1) * 1.2 | 0), C.paper);
      for (let i = 0; i < 30; i++) if (Math.sin(t * 3 + i) > .2) a.px(hash(i, 3) * a.w, hash(i, 9) * a.h, C.peri);
    },
  };

  /* ---------- the hero sky: a dithered night over an earth arc, with a particle flower ---------- */
  function Sky(canvas, host) {
    const ctx = canvas.getContext("2d");
    let w = 0, h = 0, img = null, base = null, stars = [], bursts = [];
    function size() {
      const r = host.getBoundingClientRect(), sc = 3;
      w = Math.max(64, Math.ceil(r.width / sc)); h = Math.max(48, Math.ceil(r.height / sc));
      canvas.width = w; canvas.height = h; img = ctx.createImageData(w, h);
      const R = rng(29); stars = []; bursts = [];
      for (let i = 0; i < w * h / 70; i++) stars.push([R() * w | 0, R() * h * .8 | 0, R() * 6.28, .6 + R() * 2]);
      for (let i = 0; i < 7; i++) bursts.push([R() * w | 0, R() * h * .72 | 0, R() * 6.28, 2 + (R() * 3 | 0)]);
      base = new Float32Array(w * h);
      const R0 = w * 1.3, ex = w * .5, ey = h + R0 * .74;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) base[y * w + x] = Math.hypot(x - ex, y - ey) - R0;
    }
    function draw(t) {
      if (!img) return;
      const d = img.data;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = y * w + x, o = i * 4, e = base[i];
        let c;
        if (e < 0) { const land = Math.sin((x + t * 2) * .09) * Math.sin(y * .21 + x * .03) > .45; c = pick(land ? [C.green, C.cobalt, C.deep] : [C.peri, C.violet, C.deep], -e / (h * .22), x, y); }
        else if (e < 2) c = C.peri;
        else c = pick([C.ink, C.deep, C.cobalt], y / h, x, y);
        d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
      }
      const put = (x, y, c) => { x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= w || y >= h) return; const o = (y * w + x) * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; };
      for (const [x, y, ph, sp] of stars) { const v = Math.sin(t * sp + ph); if (v > -.2) put(x, y, v > .6 ? C.white : C.peri); }
      for (const [x, y, ph, r] of bursts) { const k = Math.max(0, Math.round(r * (.5 + .5 * Math.sin(t * 1.3 + ph)))); put(x, y, C.white); for (let i = 1; i <= k; i++) { const c = i === k ? C.peri : C.white; put(x + i, y, c); put(x - i, y, c); put(x, y + i, c); put(x, y - i, c); } }
      const cyc = (t * .09) % 1, f = cyc < .2 ? cyc / .2 : cyc < .62 ? 1 : cyc < .86 ? 1 - (cyc - .62) / .24 : 0, e = f * f * (3 - 2 * f), round = Math.floor(t * .09);
      const kk = [3, 5, 7, 4][round % 4], cx = w * .5, cy = h * .47, Rf = Math.min(w, h) * .36, R = rng(1234 + round);
      for (let i = 0; i < 280; i++) { const th = i / 280 * Math.PI * 2, rr = Math.cos(kk * th) * Rf, fx = cx + rr * Math.cos(th + t * .05), fy = cy + rr * Math.sin(th + t * .05) * .85, sx = R() * w, sy = R() * h; put(sx + (fx - sx) * e, sy + (fy - sy) * e, i % 4 ? C.pink : C.peri); }
      for (const [px, py] of [[.08, .3], [.93, .56], [.62, .9], [.3, .86], [.55, .18]]) { const x = px * w, y = py * h; for (let i = -2; i <= 2; i++) { put(x + i, y, C.peri); put(x, y + i, C.peri); } }
      for (let y = 4; y < h * .3; y += 4) for (let x = w * .86; x < w - 2; x += 4) put(x, y, C.violet);
      ctx.putImageData(img, 0, 0);
    }
    return { size, draw };
  }

  /* ---------- the pixel headline, with a heavy stepped shadow ---------- */
  function title(canvas, lines, maxW, glitch) {
    const L = lines.map(s => s.length * 6 - 1), cols = Math.max(...L), depth = 3, gap = 3;
    const s = Math.max(3, Math.min(11, Math.floor(maxW / (cols + depth))));
    const W = (cols + depth) * s, H = (lines.length * 7 + (lines.length - 1) * gap + depth) * s;
    canvas.width = W * PX; canvas.height = H * PX; canvas.style.width = W + "px"; canvas.style.height = H + "px";
    const x = canvas.getContext("2d"), S = s * PX;
    x.clearRect(0, 0, canvas.width, canvas.height);
    lines.forEach((ln, li) => {
      const ox = (cols - L[li]) / 2 * S, oy = li * (7 + gap) * S, jx = glitch ? Math.round((Math.random() - .5) * glitch * 6) * S : 0;
      for (let k = depth; k >= 1; k--) glyphs(x, ln, ox + k * S + jx, oy + k * S, S, k === depth ? "#0d0b1f" : k === 1 ? "#5a46e6" : "#14126a");
      if (glitch) { glyphs(x, ln, ox + jx - 2 * S, oy, S, "rgba(255,92,173,.85)"); glyphs(x, ln, ox + jx + 2 * S, oy, S, "rgba(154,163,255,.85)"); }
      glyphs(x, ln, ox + jx, oy, S, (r, c, gx, gy) => { const b = BAY[((gy / S | 0) & 3) * 4 + ((gx / S | 0) & 3)]; return r / 6 * .85 > b ? "#c9cdff" : "#fbfaff"; });
    });
    return s;
  }

  /* ---------- evidence chips ---------- */
  const CHIP = { DESK: "DESK", STACK: "LEDGER", DC: "DECODE" };
  const href = r => r === "DESK" || r === "R1" ? "#desk" : r === "STACK" ? "#q-2026-Q4" : r === "R10" ? "#ls-14" : r === "DC" ? "#dchost" : r === "R2" ? "#round2" : /^R\d+$/.test(r) ? "#r" + r.slice(1) + "host" : "#q-" + r;
  const tip = r => r === "STACK" ? "Open the prediction ledger for 2026 Q4" : r === "DESK" ? "Open the Desk's summary answer" : r === "R10" ? "Open the October chapter that holds Round 10" : /^R\d+$|^DC$/.test(r) ? "Open this round on the Desk" : "Open the evidence card " + r + " on the Desk";
  function chip(r) { const a = mk("a", "lx-chip", CHIP[r] || r); a.href = href(r); a.title = tip(r); return a; }
  function rich(parent, text) {
    const re = /\s*\{([A-Za-z0-9 ,.\-]+)\}/g; let last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) parent.appendChild(document.createTextNode(text.slice(last, m.index)));
      const span = mk("span", "lx-refs");
      m[1].split(",").map(s => s.trim()).filter(Boolean).forEach(r => { span.appendChild(document.createTextNode(" ")); span.appendChild(chip(r)); });
      parent.appendChild(span); last = m.index + m[0].length;
    }
    if (last < text.length) parent.appendChild(document.createTextNode(text.slice(last)));
    return parent;
  }
  const fmt = s => { const [i, f] = String(s).split("."); return i.replace(/\B(?=(\d{3})+(?!\d))/g, ",") + (f ? "." + f : ""); };

  /* ---------- windows ---------- */
  function win(name, cls, scale) {
    const w = mk("div", "lx-win " + (cls || "")), bar = mk("div", "lx-bar"), tag = mk("span", "lx-tag");
    tag.appendChild(label(name, scale || 1.5, "#0d0b1f"));
    bar.append(tag, mk("span", "lx-sq"), mk("span", "lx-sq"), mk("span", "lx-sq"));
    const body = mk("div", "lx-body"); w.append(bar, body);
    return { w, body };
  }
  const CAPS = t => /^[A-Z][A-Z.]+$/.test(t || "");
  const LISTNAME = t => CAPS(t) ? t : /^Questions|^Open questions/.test(t) ? "OPEN.QUESTIONS" : /^What would|^Signals/.test(t) ? "TRIPWIRES" : /^Where the Desk/.test(t) ? "AGAINST.THE.MARKET" : /^The tells/.test(t) ? "TELLS" : "NOTES";
  const LISTHEAD = { TRIPWIRES: "Tripwires: signs that would change this picture" };
  function block(b) {
    if (b.type === "p") return rich(mk("p"), b.text);
    if (b.type === "h") return mk("h3", "lx-h3", b.text);
    if (b.type === "pull") { const q = mk("blockquote", "lx-pull"); q.appendChild(rich(mk("p"), b.text)); return q; }
    if (b.type === "comic") { const { w, body } = win(b.label, "lx-comic"); body.append(mk("span", "lx-cv", "Comic view, checked"), rich(mk("p"), b.text)); return w; }
    if (b.type === "fig") {
      const { w, body } = win("FIG." + b.key, "lx-fig"), f = mk("figure"), max = Math.max(...b.rows.map(r => r.value)) || 1, list = mk("div", "lx-bars");
      f.appendChild(mk("figcaption", "lx-ftitle", b.title)); list.setAttribute("role", "list");
      b.rows.forEach((r, i) => {
        const row = mk("div", "lx-row"), tr = mk("span", "lx-track"), fill = mk("span", "lx-fill d" + (i % 3) + (r.value === max ? " top" : ""));
        row.setAttribute("role", "listitem"); fill.dataset.w = Math.max(r.value > 0 ? .8 : 0, r.value / max * 100).toFixed(2);
        tr.appendChild(fill); row.append(mk("span", "lx-rl", r.label), tr, mk("span", "lx-rv", fmt(r.show))); list.appendChild(row);
      });
      f.append(list, rich(mk("p", "lx-cap"), b.caption)); body.appendChild(f); return w;
    }
    if (b.type === "split") {
      const { w, body } = win("FUTURES.ODDS", "lx-fig"), f = mk("figure"), lw = Math.max(4.5, Math.max(...b.rows.map(r => r.label.length)) * .66);
      f.appendChild(mk("figcaption", "lx-ftitle", b.title));
      b.rows.forEach(r => {
        const row = mk("div", "lx-srow"), bar = mk("span", "lx-stack"); row.style.gridTemplateColumns = lw.toFixed(2) + "em minmax(0, 1fr)";
        row.appendChild(mk("span", "lx-rl", r.label));
        r.values.forEach((v, i) => { const seg = mk("span", "lx-seg s" + i, v >= 6 ? String(v) : ""); seg.style.width = v + "%"; seg.title = b.series[i] + ": " + v; bar.appendChild(seg); });
        bar.setAttribute("aria-hidden", "true");
        row.append(bar, mk("span", "lx-vh", r.label + ": " + r.values.map((v, i) => b.series[i] + " " + v).join(", ") + "."));
        f.appendChild(row);
      });
      const lg = mk("ul", "lx-legend"); b.series.forEach((s, i) => { const li = mk("li"); li.append(mk("i", "lx-seg s" + i), document.createTextNode(s)); lg.appendChild(li); });
      f.append(lg, rich(mk("p", "lx-cap"), b.caption)); body.appendChild(f); return w;
    }
    if (b.type === "facts") {
      const { w, body } = win(b.label, "lx-facts"), g = mk("dl", "lx-fgrid");
      b.items.forEach(it => { const d = mk("div", "lx-fact"); d.append(mk("dt", "lx-fn", it.n), rich(mk("dd"), it.t)); g.appendChild(d); });
      body.appendChild(g); return w;
    }
    if (b.type === "dates") {
      const { w, body } = win("CALENDAR.LOG", "lx-dates"), ol = mk("ol", "lx-tl");
      body.appendChild(mk("h4", "lx-ftitle", b.label));
      b.items.forEach(it => { const li = mk("li"); li.append(mk("b", "lx-td", it.d), rich(mk("span"), it.t)); ol.appendChild(li); });
      body.appendChild(ol); return w;
    }
    if (b.type === "list" || b.type === "tips") {
      const { w, body } = win(b.type === "tips" ? "READ.ME" : LISTNAME(b.label), "lx-list"), ul = mk("ul", "lx-ul");
      const head = CAPS(b.label) ? LISTHEAD[b.label] : b.label;
      if (head) body.appendChild(mk("h4", "lx-ftitle", head));
      b.items.forEach(t => ul.appendChild(rich(mk("li"), t)));
      body.appendChild(ul); return w;
    }
    return mk("p", null, b.text || "");
  }

  /* ---------- build the page: three views on the same twelve themes (REQ-024) ---------- */
  let pond = null;
  const VIEWS = (DATA.views || []).filter(v => v && v.id), THEMES = DATA.themes || [];
  if (!VIEWS.length || THEMES.length !== 12) return;
  const byId = {}; VIEWS.forEach(v => { byId[v.id] = v; });
  const hero = $("lxHero"), desk = $("lxDesk"), skyCv = $("lxSky"), titleCv = $("lxTitle"), book = $("lxBook"), nav = $("lxNav"), read = $("lxRead");
  if (!hero || !book || !nav || !read) return;
  const two = n => String(n).padStart(2, "0");
  const sid = (v, n) => "ls3-" + v + "-" + two(n);
  const themeName = n => n ? THEMES[n - 1].label.charAt(0) + THEMES[n - 1].label.slice(1).toLowerCase() : "Intro";
  const chapterOf = (v, n) => { const V = byId[v]; if (!V) return null; return n === 0 ? V.intro : (V.chapters || []).find(c => c.num === two(n)) || null; };
  const firstReady = () => (VIEWS.find(v => v.ready) || VIEWS[0]).id;
  // which view: a link to a section wins, then the reader's last choice, then the owner's order
  const fromHash = () => { const m = /^#ls3-(gov|biz|ret)(?:-\d\d)?$/.exec(decodeURIComponent(location.hash || "")); return m && byId[m[1]] ? m[1] : null; };
  const saved = getK("mfd-lx-view", "");
  let active = fromHash() || (byId[saved] ? saved : VIEWS[0].id);
  const replaceHash = id => { try { history.replaceState(null, "", "#" + id); } catch (e) { location.replace("#" + id); } };
  // the October 2026 to December 2026 links (#ls2-NN) open the same part of the chosen view
  const mapOld = () => { const m = /^#ls2-(\d\d)$/.exec(location.hash || ""); if (m) replaceHash(sid(active, Math.min(12, +m[1]))); };
  mapOld();

  const status = $("lxStatus");
  if (status) status.textContent = "2026 Q4 \u00b7 " + VIEWS.length + " VIEWS \u00b7 12 THEMES \u00b7 " + fmt(String(DATA.words || 0)) + " WORDS" + (DATA.traced ? " \u00b7 " + fmt(String(DATA.traced)) + " NUMBERS TRACED" : "");
  // the subtitle in pixel letters: one line on wide screens, two lines on phones
  const SUB = String(DATA.subtitle || "The 2026 Q4 evidence in three views").toUpperCase(), subBox = $("lxSub");
  const SUB2 = (() => { const w = SUB.split(" "); let best = [SUB, ""], gap = 1e9; for (let i = 1; i < w.length; i++) { const a = w.slice(0, i).join(" "), b = w.slice(i).join(" "), g = Math.abs(a.length - b.length); if (g < gap) { gap = g; best = [a, b]; } } return best; })();
  let subW = 0;
  function drawSub(W) {
    if (!subBox || Math.abs(W - subW) < 40) return;
    subW = W; subBox.replaceChildren();
    const room = W * .92, one = [2, 1.5].find(s => labelW(SUB, s) <= room);
    const lines = one ? [SUB] : SUB2, s = one || (labelW(lines[0], 1.5) <= room ? 1.5 : 1);
    lines.forEach(t => subBox.appendChild(label(t, s, "#efecf8", "#14126a")));
  }

  // the view toggle, the same buttons at the top of the page and beside the story
  const toggles = [];
  function makeToggle(cls, withShort) {
    const g = mk("div", "lx-toggle " + cls); g.setAttribute("role", "group"); g.setAttribute("aria-label", "Choose a view");
    VIEWS.forEach(v => {
      const b = mk("button"); b.type = "button"; b.dataset.view = v.id; b.title = (v.about || v.name + " view: " + v.short) + (v.ready ? "" : " This view is being written.");
      b.appendChild(mk("b", null, v.name));
      if (withShort && v.short) b.appendChild(mk("span", null, v.short));
      b.addEventListener("click", () => setView(v.id, { keep: true }));
      g.appendChild(b);
    });
    toggles.push(g); return g;
  }
  const tbox = $("lxTitleBox"), cta = $("lxCta");
  if (tbox) { const ht = makeToggle("lx-thero", true); if (subBox && subBox.nextSibling) tbox.insertBefore(ht, subBox.nextSibling); else tbox.appendChild(ht); }

  // hero windows, one per theme (the bar label needs 9 px a letter at size 1.5, plus 42 px of bar)
  const SLOTS = [[3, 10, "L"], [20, 4, "M"], [37, 9, "S"], [52, 3, "M"], [68, 8, "S"], [82, 4, "L"], [2, 46, "M"], [84, 40, "M"], [5, 72, "L"], [23, 78, "S"], [64, 74, "M"], [82, 72, "M"]];
  const SIZES = { S: [60, 38], M: [72, 44], L: [88, 56] };
  const heroArts = [], wins = [];
  THEMES.forEach((th, i) => {
    let [sx, sy, sz] = SLOTS[i];
    const name = th.num + "." + th.label;
    if (labelW(name, 1.5) + 44 > SIZES[sz][0] * 2) sz = labelW(name, 1.5) + 44 > SIZES.M[0] * 2 ? "L" : "M";
    const [aw, ah] = SIZES[sz];
    const a = mk("a", "lx-win");
    const bar = mk("div", "lx-bar"), tag = mk("span", "lx-tag");
    tag.appendChild(label(name, 1.5, "#0d0b1f"));
    bar.append(tag, mk("span", "lx-sq"), mk("span", "lx-sq"), mk("span", "lx-sq"));
    const art = new Art(aw, ah, th.art); art.c.style.setProperty("--aw", aw * 2 + "px"); art.c.style.setProperty("--ah", ah * 2 + "px");
    a.append(bar, art.c); desk.appendChild(a); heroArts.push(art);
    wins.push({ el: a, n: i + 1, sx, sy, w: aw * 2 + 4, h: ah * 2 + 23 });
  });
  function heroLinks() {
    const V = byId[active];
    wins.forEach(o => { const ch = chapterOf(active, o.n); o.el.href = "#" + sid(active, o.n); o.el.setAttribute("aria-label", V.name + " view, part " + o.n + ": " + (ch ? ch.title : themeName(o.n) + ", being written")); });
    if (cta) cta.href = "#" + sid(active, 0);
  }
  let zTop = 10, gridMode = false;
  // decided before the view is shown, so a link straight to a part scrolls to the right place
  function decideGrid() {
    const W = hero.getBoundingClientRect().width || document.documentElement.clientWidth || innerWidth;
    gridMode = W < 980 || !FINE && W < 1100;
    hero.classList.toggle("lx-grid", gridMode);
    title(titleCv, ["WHERE MONEY", "IS HEADING"], Math.min(W * (gridMode ? .9 : .5), 680), 0);
    drawSub(W);
    return W;
  }
  function layout() {
    const W = decideGrid();
    if (gridMode) hero.style.minHeight = "";
    if (gridMode || view.hidden) return;
    // on short screens the hero grows just enough for a row of windows above and below the title and the toggle
    const need = Math.ceil($("lxTitleBox").getBoundingClientRect().height + 2 * (SIZES.M[1] * 2 + 23 + 26) + 32);
    const was = read.getBoundingClientRect().top;
    hero.style.minHeight = "max(" + need + "px, clamp(600px, calc(100svh - var(--lx-top)), 900px))";
    // a reader already sent to a part stays on it (browsers without scroll anchoring would move the text)
    const now = read.getBoundingClientRect().top;
    if (was < innerHeight * .5 && Math.abs(now - was) > 1) scrollBy(0, now - was);
    const H = hero.getBoundingClientRect().height - 32, tb = $("lxTitleBox").getBoundingClientRect(), dr = desk.getBoundingClientRect();
    const tl = tb.left - dr.left - 12, tr = tb.right - dr.left + 12, tt = tb.top - dr.top - 12, tbm = tb.bottom - dr.top + 12;
    for (const o of wins) {
      let x = o.sx / 100 * W, y = o.sy / 100 * H;
      x = Math.min(Math.max(6, x), W - o.w - 10); y = Math.min(Math.max(6, y), H - o.h - 10);
      if (x < tr && x + o.w > tl && y < tbm && y + o.h > tt) y = (y + o.h / 2 < (tt + tbm) / 2) ? Math.max(6, tt - o.h - 4) : Math.min(H - o.h - 10, tbm + 4);
      o.x = x; o.y = y; o.el.style.left = x + "px"; o.el.style.top = y + "px";
    }
  }
  // drag a window by any part, a short press opens the part
  wins.forEach(o => {
    let sx = 0, sy = 0, ox = 0, oy = 0, moved = false, down = false;
    o.el.addEventListener("pointerdown", e => { if (gridMode || e.button !== 0) return; down = true; moved = false; sx = e.clientX; sy = e.clientY; ox = o.x; oy = o.y; o.el.style.zIndex = ++zTop; o.el.setPointerCapture(e.pointerId); });
    o.el.addEventListener("pointermove", e => { if (!down) return; const dx = e.clientX - sx, dy = e.clientY - sy; if (!moved && Math.hypot(dx, dy) < 5) return; moved = true; o.x = ox + dx; o.y = oy + dy; o.el.style.left = o.x + "px"; o.el.style.top = o.y + "px"; });
    o.el.addEventListener("pointerup", () => { down = false; });
    o.el.addEventListener("pointercancel", () => { down = false; });
    o.el.addEventListener("click", e => { if (moved) { e.preventDefault(); moved = false; } });
    o.el.addEventListener("dragstart", e => e.preventDefault());
  });

  // menu bar
  const drop = $("lxDrop"), partsBtn = $("lxPartsBtn");
  function buildDrop() {
    if (!drop) return;
    const ol = mk("ol");
    for (let n = 0; n <= 12; n++) { const ch = chapterOf(active, n), li = mk("li"), a = mk("a"); a.href = "#" + sid(active, n); a.append(mk("span", null, two(n)), mk("span", null, ch ? ch.title : themeName(n) + " (being written)")); li.appendChild(a); ol.appendChild(li); }
    drop.replaceChildren(ol); drop.setAttribute("aria-label", "Jump to a part of the " + byId[active].name + " view");
  }
  if (drop) drop.addEventListener("click", e => { if (e.target.closest("a")) { drop.hidden = true; partsBtn.setAttribute("aria-expanded", "false"); } });
  if (partsBtn) partsBtn.addEventListener("click", () => { const open = drop.hidden; drop.hidden = !open; partsBtn.setAttribute("aria-expanded", String(open)); });
  document.addEventListener("click", e => { if (drop && !drop.hidden && !e.target.closest("#lxDrop, #lxPartsBtn")) { drop.hidden = true; partsBtn.setAttribute("aria-expanded", "false"); } });
  const go = id => { if (location.hash === "#" + id) { const t = $(id); if (t) t.scrollIntoView(); } else location.hash = "#" + id; };
  const readBtn = $("lxReadBtn"); if (readBtn) readBtn.addEventListener("click", () => go(sid(active, 0)));
  const oldBtn = $("lxOldBtn"); if (oldBtn) oldBtn.addEventListener("click", () => go("lxV1"));

  // the reader: one box per view, the boxes not chosen stay hidden
  function section(v, ch, n) {
    const sec = mk("section", "lx-part"); sec.id = ch.id; sec.setAttribute("aria-labelledby", ch.id + "-h"); sec.dataset.n = n;
    const head = mk("header", "lx-head"), h2 = mk("h2"), lab = n ? ch.label : "INTRO";
    head.appendChild(label("PART " + two(n) + " \u00b7 " + lab, 2, "#2323b8"));
    head.appendChild(mk("span", "lx-vtag", v.name + " view"));
    h2.id = ch.id + "-h"; h2.append(mk("span", "lx-vh", "Part " + n + ". "), document.createTextNode(ch.title)); head.appendChild(h2);
    if (ch.kicker) head.appendChild(mk("p", "lx-kicker", ch.kicker));
    const mw = win(two(n) + "." + lab, "lx-margin"); mw.w.setAttribute("aria-hidden", "true");
    const ma = new Art(72, 44, ch.art || (n ? THEMES[n - 1].art : "pond")); ma.draw(2.5 + n * .7); mw.body.appendChild(ma.c); mw.body.style.padding = "0"; head.appendChild(mw.w);
    sec.appendChild(head);
    (ch.blocks || []).forEach(b => sec.appendChild(block(b)));
    if (ch.rounds && ch.rounds.length) { const t = mk("p", "lx-trail"); t.appendChild(document.createTextNode("Read for this part:")); ch.rounds.forEach(r => { t.appendChild(document.createTextNode(" ")); t.appendChild(chip(r)); }); sec.appendChild(t); }
    return sec;
  }
  function jump(text, v, n) { const b = mk("button", "lx-jump", text); b.type = "button"; b.addEventListener("click", () => setView(v, { n })); return b; }
  function placeholder(v, n) {
    const sec = mk("section", "lx-part lx-wip"); sec.id = sid(v.id, n); sec.dataset.n = n; sec.setAttribute("aria-labelledby", sec.id + "-h");
    const { w, body } = win(two(n) + "." + (n ? THEMES[n - 1].label : "INTRO"), "lx-wipwin"), h = mk("h2", "lx-wiph"); h.id = sec.id + "-h";
    const ready = byId[firstReady()];
    if (n === 0) {
      h.textContent = "The " + v.name.toLowerCase() + " view is being written";
      body.append(h, mk("p", null, "This view reads the same evidence from the seat of " + (v.short || "another reader") + ". It will follow the same twelve themes, so you can switch at any point and stay on the same theme. Until it is ready, the " + ready.name.toLowerCase() + " view is complete."));
      if (ready.id !== v.id) body.appendChild(jump("Read the " + ready.name.toLowerCase() + " view", ready.id, 0));
    } else {
      h.textContent = "Part " + two(n) + ": " + themeName(n);
      body.append(h, mk("p", null, "Being written for the " + v.name.toLowerCase() + " view."));
      if (ready.id !== v.id && chapterOf(ready.id, n)) body.appendChild(jump("Read part " + two(n) + " in the " + ready.name.toLowerCase() + " view", ready.id, n));
    }
    sec.appendChild(w); return sec;
  }
  function ending(v) {
    const d = mk("div", "lx-endbox"), end = mk("p", "lx-end");
    end.append(mk("i"), document.createTextNode("END OF THE " + v.name.toUpperCase() + " VIEW \u00b7 GENERAL EDUCATION, NOT FINANCIAL ADVICE"));
    const p = mk("p", "lx-next"); p.appendChild(document.createTextNode("Read the same twelve themes from another seat:"));
    VIEWS.filter(o => o.id !== v.id).forEach(o => { p.appendChild(document.createTextNode(" ")); p.appendChild(jump(o.name + " view" + (o.ready ? "" : ", being written"), o.id, 0)); });
    d.append(end, p); return d;
  }
  const boxes = [];
  book.replaceChildren();
  VIEWS.forEach(v => {
    const box = mk("div", "lx-view"); box.id = "ls3-" + v.id; box.dataset.view = v.id; box.hidden = v.id !== active;
    for (let n = 0; n <= 12; n++) { const ch = chapterOf(v.id, n); box.appendChild(ch ? section(v, ch, n) : placeholder(v, n)); }
    box.appendChild(ending(v)); book.appendChild(box); boxes.push(box);
  });

  // the side nav: the toggle, then short lowercase words, the current one darker
  const navToggle = makeToggle("lx-tnav", false), navMeta = mk("span", "lx-meta"), navList = mk("ol");
  let links = [];
  function buildNav() {
    navMeta.textContent = "2026 q4, the " + byId[active].name.toLowerCase() + " view";
    navList.replaceChildren(); links = [];
    for (let n = 0; n <= 12; n++) {
      const ch = chapterOf(active, n), li = mk("li"), a = mk("a"); a.href = "#" + sid(active, n); a.title = ch ? ch.title : themeName(n) + " (being written)";
      a.append(mk("b", null, two(n)), document.createTextNode(n ? THEMES[n - 1].label.toLowerCase() : "intro"));
      if (!ch) a.classList.add("lx-wipa");
      li.appendChild(a); navList.appendChild(li); links.push(a);
    }
  }
  const markCurrent = i => { links.forEach((a, k) => k === i ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current")); const cur = links[i]; if (cur && cur.scrollIntoView && innerWidth <= 900) cur.scrollIntoView({ block: "nearest", inline: "center" }); };
  const tools = mk("div", "lx-tools"), sizeBtn = mk("button", null, "text size"), waterBtn = mk("button", null, "still water");
  sizeBtn.type = waterBtn.type = "button"; tools.append(sizeBtn, waterBtn);
  nav.append(mk("span", "lx-tcap", "read it as"), navToggle, mk("b", "lx-name", "where money is heading"), navMeta, navList, tools);
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { const box = e.target.closest(".lx-view"); if (box && box.dataset.view === active) markCurrent(+e.target.dataset.n); } }, { rootMargin: "-38% 0px -56% 0px" });
    book.querySelectorAll(".lx-part").forEach(s => io.observe(s));
    const grow = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { e.target.querySelectorAll(".lx-fill").forEach(f => { f.style.width = f.dataset.w + "%"; }); grow.unobserve(e.target); } }, { rootMargin: "0px 0px -12% 0px" });
    book.querySelectorAll(".lx-fig").forEach(f => grow.observe(f));
  } else book.querySelectorAll(".lx-fill").forEach(f => { f.style.width = f.dataset.w + "%"; });

  // which part the reader is in now, or -1 above or below the story
  function currentN() {
    const r = read.getBoundingClientRect(), line = innerHeight * .4;
    if (r.top > line || r.bottom < line) return -1;
    const box = boxes.find(b => b.dataset.view === active); let n = 0;
    if (box) box.querySelectorAll(".lx-part").forEach(s => { if (s.getBoundingClientRect().top <= line) n = +s.dataset.n; });
    return n;
  }
  // switch views: the same theme stays on screen, and a link to the old view's part becomes a link to the new one
  function setView(v, opts) {
    if (!byId[v]) return;
    opts = opts || {};
    const n = opts.n != null ? opts.n : opts.keep && v !== active ? currentN() : -1;
    active = v; setK("mfd-lx-view", v);
    boxes.forEach(b => { b.hidden = b.dataset.view !== v; });
    toggles.forEach(g => g.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.view === v))));
    heroLinks(); buildDrop(); buildNav();
    if (pond) pond.invalidate();
    if (n >= 0) { const t = $(sid(v, n)); if (t) { t.scrollIntoView(); replaceHash(sid(v, n)); markCurrent(n); } }
    else { const m = /^#ls3-(gov|biz|ret)(-\d\d)?$/.exec(location.hash || ""); if (m && m[1] !== v) replaceHash("ls3-" + v + (m[2] || "")); }
  }
  // a link to another view's part opens that view first; this runs before the page router scrolls
  addEventListener("hashchange", () => { mapOld(); const v = fromHash(); if (v && v !== active) setView(v, {}); });
  setView(active, {});

  // text size, kept between visits
  const SIZES_T = ["15.5px", "16.5px", "18px"];
  let sizeI = Math.max(0, SIZES_T.indexOf(getK("mfd-lx-size", "16.5px")));
  const applySize = () => { view.style.setProperty("--lx-fs", SIZES_T[sizeI]); sizeBtn.textContent = "text size: " + ["small", "medium", "large"][sizeI]; if (pond) pond.invalidate(); };
  const cycleSize = () => { sizeI = (sizeI + 1) % SIZES_T.length; setK("mfd-lx-size", SIZES_T[sizeI]); applySize(); };
  sizeBtn.addEventListener("click", cycleSize);
  const textBtn = $("lxTextBtn"); if (textBtn) textBtn.addEventListener("click", cycleSize);

  // the sticky offset under the site bar
  const bar = document.querySelector("header.sitebar");
  const setTop = () => { const h = (bar ? bar.getBoundingClientRect().height : 96) + "px"; view.style.setProperty("--lx-top", h); document.documentElement.style.setProperty("--mfd-top", h); };
  addEventListener("resize", setTop);

  /* ---------- the pond: WebGL water, koi, lily pads and ripples that bend the words ---------- */
  function Pond() {
    const bg = $("lxPondBg"), fxc = $("lxPondFx");
    const GL = cv => { const o = { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: false, powerPreference: "low-power" }; return cv && (cv.getContext("webgl", o) || cv.getContext("experimental-webgl", o)); };
    const gA = GL(bg);
    if (!gA) return null;
    const useFx = FINE && !RM;
    const gB = useFx ? GL(fxc) : null;
    if (!gB && fxc) fxc.style.display = "none";
    const HEAD = "#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\n";
    const VS_SPR = "attribute vec2 aP;attribute vec2 aU;attribute float aA;uniform vec2 uV;varying vec2 vU;varying float vA;void main(){vU=aU;vA=aA;gl_Position=vec4(aP.x/uV.x*2.0-1.0,1.0-aP.y/uV.y*2.0,0.0,1.0);}";
    const FS_SPR = HEAD + "uniform sampler2D uT;varying vec2 vU;varying float vA;void main(){gl_FragColor=texture2D(uT,vU)*vA;}";
    const VS_FULL = "attribute vec2 aP;void main(){gl_Position=vec4(aP,0.0,1.0);}";
    const FS_SCENE = HEAD + [
      "uniform sampler2D uW;uniform sampler2D uF;uniform vec2 uV;uniform vec2 uG;uniform float uS;uniform float uC;uniform float uT;uniform vec4 uK;uniform float uFade;",
      "float caus(vec2 q,float t){vec2 p=q;float c=0.0;for(int i=0;i<3;i++){float fi=float(i);p+=vec2(sin(p.y*1.7+t*1.3+fi),cos(p.x*1.5-t*1.1+fi*1.7))*0.45;c+=abs(sin(p.x*2.2+p.y*1.4));}c/=3.0;return pow(max(0.0,1.0-c),7.0);}",
      "void main(){",
      " vec2 p=vec2(gl_FragCoord.x,uV.y*uS-gl_FragCoord.y)/uS;",
      " vec4 w=texture2D(uW,p/(uG*uC));vec2 n=(w.rg-0.5)*2.0;float h=(w.b-0.5)*2.0;",
      " vec2 bz=vec2(sin(p.x*0.011+uT*0.6)*0.5+sin(p.x*0.023-p.y*0.017+uT*0.9)*0.35,cos(p.y*0.013-uT*0.5)*0.5+sin(p.y*0.021+p.x*0.009+uT*0.7)*0.35)*0.055;",
      " vec2 g=n+bz;",
      " vec2 fu=(p+g*16.0)/uV;fu.y=1.0-fu.y;vec4 f=texture2D(uF,fu);",
      " float inK=step(uK.x,p.x)*step(p.x,uK.z)*step(uK.y,p.y)*step(p.y,uK.w);f*=mix(1.0,uFade,inK);",
      " vec3 col=vec3(0.984,0.984,0.973)*(1.0-f.a)+f.rgb;",
      " col-=vec3(0.052,0.047,0.040)*caus(p*0.0085+g*0.9,uT*0.22);",
      " vec3 N=normalize(vec3(-g*1.7,1.0));vec3 L=normalize(vec3(-0.55,-0.7,0.45));",
      " float sh=dot(N,L)-L.z;col*=1.0+sh*1.25;",
      " col+=vec3(1.0)*pow(max(dot(reflect(-L,N),vec3(0.0,0.0,1.0)),0.0),36.0)*0.10*smoothstep(0.02,0.2,length(g));",
      " col-=vec3(0.018,0.010,0.0)*h;",
      " gl_FragColor=vec4(col,1.0);}"
    ].join("\n");
    const FS_FX = HEAD + [
      "uniform sampler2D uW;uniform sampler2D uS;uniform sampler2D uX;uniform vec2 uV;uniform vec2 uG;uniform float uC;uniform vec2 uTS;uniform vec2 uO;uniform float uStr;uniform float uCa;",
      "void main(){",
      " vec2 p=vec2(gl_FragCoord.x,uV.y-gl_FragCoord.y);",
      " vec2 g=(texture2D(uW,p/(uG*uC)).rg-0.5)*2.0;float pa=smoothstep(0.07,0.26,length(g));",
      " if(pa<0.004){gl_FragColor=vec4(0.0);return;}",
      " vec2 d=g*uStr;vec2 q=p+uO;",
      " vec4 r=texture2D(uX,(q-d*(1.0+uCa))/uTS);vec4 gg=texture2D(uX,(q-d)/uTS);vec4 b=texture2D(uX,(q-d*(1.0-uCa))/uTS);",
      " float o=texture2D(uX,q/uTS).a;o=max(o,texture2D(uX,(q+vec2(1.3,0.0))/uTS).a);o=max(o,texture2D(uX,(q-vec2(1.3,0.0))/uTS).a);o=max(o,texture2D(uX,(q+vec2(0.0,1.3))/uTS).a);o=max(o,texture2D(uX,(q-vec2(0.0,1.3))/uTS).a);",
      " vec3 ink=gg.a>0.02?gg.rgb/gg.a:(r.a>0.02?r.rgb/r.a:vec3(0.18));",
      " vec3 sc=texture2D(uS,gl_FragCoord.xy/uV).rgb;",
      " vec3 col=vec3(mix(sc.r,ink.r,r.a),mix(sc.g,ink.g,gg.a),mix(sc.b,ink.b,b.a));",
      " float a=pa*max(o,max(r.a,max(gg.a,b.a)));",
      " gl_FragColor=vec4(col*a,a);}"
    ].join("\n");

    function makeCtx(gl) {
      const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
      const prog = (vs, fs) => { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs)); gl.bindAttribLocation(p, 0, "aP"); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); } return { p, u, aU: gl.getAttribLocation(p, "aU"), aA: gl.getAttribLocation(p, "aA") }; };
      const tex = () => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t; };
      const k = { gl, spr: prog(VS_SPR, FS_SPR), tex, full: gl.createBuffer(), vb: gl.createBuffer(), fbos: {} };
      gl.bindBuffer(gl.ARRAY_BUFFER, k.full); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
      k.atlas = tex(); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, ATLAS);
      k.wave = tex();
      k.fbo = (name, w, h) => { let f = k.fbos[name]; if (f && f.w === w && f.h === h) return f; if (!f) { f = { t: tex(), f: gl.createFramebuffer() }; k.fbos[name] = f; } f.w = w; f.h = h; gl.bindTexture(gl.TEXTURE_2D, f.t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); gl.bindFramebuffer(gl.FRAMEBUFFER, f.f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, f.t, 0); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return f; };
      k.drawFull = p => { gl.bindBuffer(gl.ARRAY_BUFFER, k.full); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); if (p.aU >= 0) gl.disableVertexAttribArray(p.aU); if (p.aA >= 0) gl.disableVertexAttribArray(p.aA); gl.drawArrays(gl.TRIANGLES, 0, 3); };
      return k;
    }

    /* the sprite sheet: koi, small blue fish with yellow tails, minnows, lily pads, and their soft shadows */
    const AW = 512, AH = 512, ATLAS = document.createElement("canvas"); ATLAS.width = AW; ATLAS.height = AH;
    (function paint() {
      const x = ATLAS.getContext("2d");
      const koiPaths = () => {
        const body = new Path2D(); body.moveTo(250, 56); body.bezierCurveTo(247, 37, 224, 27, 188, 27); body.bezierCurveTo(148, 27, 110, 37, 86, 48); body.lineTo(74, 53); body.lineTo(74, 59); body.lineTo(86, 64); body.bezierCurveTo(110, 75, 148, 85, 188, 85); body.bezierCurveTo(224, 85, 247, 75, 250, 56); body.closePath();
        const tail = new Path2D(); tail.moveTo(84, 50); tail.bezierCurveTo(58, 40, 28, 16, 6, 10); tail.quadraticCurveTo(26, 40, 20, 56); tail.quadraticCurveTo(26, 72, 6, 102); tail.bezierCurveTo(28, 96, 58, 72, 84, 62); tail.closePath();
        const fins = new Path2D();
        fins.moveTo(206, 33); fins.bezierCurveTo(198, 14, 178, 4, 162, 7); fins.bezierCurveTo(170, 20, 184, 30, 192, 36); fins.closePath();
        fins.moveTo(206, 79); fins.bezierCurveTo(198, 98, 178, 108, 162, 105); fins.bezierCurveTo(170, 92, 184, 82, 192, 76); fins.closePath();
        fins.moveTo(130, 36); fins.quadraticCurveTo(114, 20, 100, 22); fins.quadraticCurveTo(108, 32, 118, 39); fins.closePath();
        fins.moveTo(130, 76); fins.quadraticCurveTo(114, 92, 100, 90); fins.quadraticCurveTo(108, 80, 118, 73); fins.closePath();
        return { body, tail, fins };
      };
      const shadowOf = (ox, oy, paths, blur) => { x.save(); x.translate(ox - 1000, oy); x.shadowColor = "rgba(22,36,48,1)"; x.shadowBlur = blur; x.shadowOffsetX = 1000; x.fillStyle = "#000"; paths.forEach(p => x.fill(p)); x.restore(); };
      const koi = (ox, oy, bodyCols, spotCol, spots) => {
        const P = koiPaths();
        x.save(); x.translate(ox, oy);
        x.fillStyle = "rgba(255,255,255,0.6)"; x.fill(P.tail); x.fill(P.fins);
        x.strokeStyle = "rgba(196,198,206,0.6)"; x.lineWidth = 0.8;
        for (let k = 0; k <= 10; k++) { const a = -0.95 + k * 0.19; x.beginPath(); x.moveTo(84, 56); x.lineTo(84 - Math.cos(a) * 76, 56 + Math.sin(a) * 50); x.stroke(); }
        x.strokeStyle = "rgba(190,192,200,0.5)"; x.stroke(P.fins);
        const g = x.createLinearGradient(0, 27, 0, 85); g.addColorStop(0, bodyCols[1]); g.addColorStop(0.5, bodyCols[0]); g.addColorStop(1, bodyCols[1]); x.fillStyle = g; x.fill(P.body);
        x.save(); x.clip(P.body); x.fillStyle = spotCol; x.shadowColor = spotCol; x.shadowBlur = 3;
        for (const [sx, sy, rx, ry, rot] of spots) { x.beginPath(); x.ellipse(sx, sy, rx, ry, rot, 0, Math.PI * 2); x.fill(); }
        x.restore();
        x.strokeStyle = "rgba(255,255,255,0.4)"; x.lineWidth = 2; x.beginPath(); x.moveTo(100, 56); x.quadraticCurveTo(170, 54, 238, 56); x.stroke();
        x.fillStyle = "#1d1d22"; x.beginPath(); x.arc(238, 45, 2.4, 0, 7); x.fill(); x.beginPath(); x.arc(238, 67, 2.4, 0, 7); x.fill();
        x.restore();
        const S = koiPaths(); shadowOf(ox + 256, oy, [S.body, S.tail, S.fins], 9);
      };
      koi(0, 0, ["#fffefb", "#e9e6df"], "#dd472d", [[214, 56, 27, 22, 0], [160, 45, 26, 15, .2], [116, 63, 20, 12, -.3]]);
      koi(0, 112, ["#ffc566", "#ee962f"], "rgba(255,255,255,0.93)", [[204, 63, 18, 12, .3], [140, 50, 22, 12, 0]]);
      // small blue fish with a yellow tail (cell 128 by 48)
      const blue = () => { const b = new Path2D(); b.moveTo(124, 24); b.bezierCurveTo(120, 14, 100, 12, 80, 13); b.bezierCurveTo(60, 14, 44, 18, 34, 22); b.lineTo(34, 26); b.bezierCurveTo(44, 30, 60, 34, 80, 35); b.bezierCurveTo(100, 36, 120, 34, 124, 24); b.closePath(); const t = new Path2D(); t.moveTo(38, 21); t.quadraticCurveTo(20, 10, 4, 5); t.quadraticCurveTo(14, 24, 4, 43); t.quadraticCurveTo(20, 38, 38, 27); t.closePath(); return { b, t }; };
      (() => { const P = blue(); x.save(); x.translate(0, 224); x.fillStyle = "rgba(255,210,63,0.95)"; x.fill(P.t); const g = x.createLinearGradient(0, 12, 0, 36); g.addColorStop(0, "#2148bd"); g.addColorStop(.5, "#4f7cf2"); g.addColorStop(1, "#86a8ff"); x.fillStyle = g; x.fill(P.b); x.strokeStyle = "rgba(255,255,255,0.45)"; x.lineWidth = 1.4; x.beginPath(); x.moveTo(46, 24); x.lineTo(112, 23); x.stroke(); x.fillStyle = "#101018"; x.beginPath(); x.arc(114, 20, 1.6, 0, 7); x.fill(); x.restore(); const S = blue(); shadowOf(128, 224, [S.b, S.t], 6); })();
      // minnow (cell 48 by 16)
      const minnow = () => { const m = new Path2D(); m.ellipse(27, 8, 18, 3.3, 0, 0, Math.PI * 2); m.moveTo(11, 8); m.lineTo(2, 3); m.lineTo(4, 8); m.lineTo(2, 13); m.closePath(); return m; };
      x.save(); x.translate(256, 224); x.fillStyle = "rgba(44,50,64,0.88)"; x.fill(minnow()); x.restore(); shadowOf(304, 224, [minnow()], 4);
      // lily pads (cells 192 by 192), one with a flower, and a soft pad shadow (128 by 128)
      const pad = (ox, oy, flower) => {
        x.save(); x.translate(ox + 96, oy + 96);
        const R = 84, nt = .3, p = new Path2D(); p.moveTo(0, 0); p.arc(0, 0, R, nt, Math.PI * 2 - nt); p.closePath();
        const g = x.createRadialGradient(-22, -26, 6, 0, 0, R); g.addColorStop(0, "#94d474"); g.addColorStop(.55, "#5ba84b"); g.addColorStop(1, "#3c8a3a"); x.fillStyle = g; x.fill(p);
        x.save(); x.clip(p); x.strokeStyle = "rgba(196,238,166,0.55)"; x.lineWidth = 1.4;
        for (let a = nt + .2; a < Math.PI * 2 - nt; a += .34) { x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(Math.cos(a + .1) * R * .5, Math.sin(a + .1) * R * .5, Math.cos(a) * R, Math.sin(a) * R); x.stroke(); }
        x.restore(); x.strokeStyle = "#2f6f2e"; x.lineWidth = 2.5; x.stroke(p);
        if (flower) {
          for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4 + .2, fg = x.createLinearGradient(0, 0, Math.cos(a) * 34, Math.sin(a) * 34); fg.addColorStop(0, "#ff86b6"); fg.addColorStop(1, "#ffd6e6"); x.fillStyle = fg; x.beginPath(); x.ellipse(Math.cos(a) * 17, Math.sin(a) * 17, 19, 8, a, 0, Math.PI * 2); x.fill(); }
          for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; x.fillStyle = "#ff9ac4"; x.beginPath(); x.ellipse(Math.cos(a) * 8, Math.sin(a) * 8, 11, 5.5, a, 0, Math.PI * 2); x.fill(); }
          x.fillStyle = "#ffd65a"; x.beginPath(); x.arc(0, 0, 6, 0, 7); x.fill();
        }
        x.restore();
      };
      pad(0, 288, false); pad(192, 288, true);
      x.save(); x.translate(384 + 64 - 1000, 288 + 64); x.shadowColor = "rgba(22,36,48,1)"; x.shadowBlur = 10; x.shadowOffsetX = 1000; x.fillStyle = "#000"; x.beginPath(); x.arc(0, 0, 50, 0, 7); x.fill(); x.restore();
    })();
    const CELL = { kohaku: [0, 0, 256, 112], kohakuS: [256, 0, 256, 112], orange: [0, 112, 256, 112], orangeS: [256, 112, 256, 112], blue: [0, 224, 128, 48], blueS: [128, 224, 128, 48], minnow: [256, 224, 48, 16], minnowS: [304, 224, 48, 16], pad: [0, 288, 192, 192], lotus: [192, 288, 192, 192], padS: [384, 288, 128, 128] };
    const KINDS = { kohaku: { len: 176, speed: 30, wake: .32 }, orange: { len: 150, speed: 34, wake: .28 }, blue: { len: 62, speed: 58, wake: .12 }, minnow: { len: 21, speed: 70, wake: 0 } };

    let ctxA, ctxB;
    try { ctxA = makeCtx(gA); ctxA.scene = makeProg(ctxA, FS_SCENE); if (gB) { ctxB = makeCtx(gB); ctxB.scene = makeProg(ctxB, FS_SCENE); ctxB.fx = makeProg(ctxB, FS_FX); } }
    catch (err) { return null; }
    function makeProg(k, fs) {
      const gl = k.gl, s = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; };
      const p = gl.createProgram(); gl.attachShader(p, s(gl.VERTEX_SHADER, VS_FULL)); gl.attachShader(p, s(gl.FRAGMENT_SHADER, fs)); gl.bindAttribLocation(p, 0, "aP"); gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
      const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
      return { p, u, aU: -1, aA: -1 };
    }

    /* the water: a small wave field on the CPU, uploaded as slopes each frame */
    let W = 0, H = 0, sA = 1, cell = FINE ? 8 : 10, gw = 0, gh = 0, A = null, B = null, bytes = null;
    const clamp8 = v => v < 0 ? 0 : v > 255 ? 255 : v | 0;
    function alloc() { gw = Math.ceil(W / cell) + 2; gh = Math.ceil(H / cell) + 2; A = new Float32Array(gw * gh); B = new Float32Array(gw * gh); bytes = new Uint8Array(gw * gh * 4).fill(128); }
    function step() { for (let y = 1; y < gh - 1; y++) { let i = y * gw + 1; for (let x = 1; x < gw - 1; x++, i++) B[i] = ((A[i - 1] + A[i + 1] + A[i - gw] + A[i + gw]) * .5 - B[i]) * .982; } const t = A; A = B; B = t; }
    function drop(px, py, r, amp) {
      if (!A) return;
      const cx = px / cell, cy = py / cell, R = Math.max(1.2, r / cell);
      for (let y = Math.max(1, Math.floor(cy - R)); y <= Math.min(gh - 2, Math.ceil(cy + R)); y++) for (let x = Math.max(1, Math.floor(cx - R)); x <= Math.min(gw - 2, Math.ceil(cx + R)); x++) { const d = Math.hypot(x - cx, y - cy) / R; if (d < 1) A[y * gw + x] += amp * (.5 + .5 * Math.cos(d * Math.PI)); }
    }
    function encode() {
      let mx = 0;
      for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) {
        const i = y * gw + x, sx = (A[x < gw - 1 ? i + 1 : i] - A[x > 0 ? i - 1 : i]) * .5, sy = (A[y < gh - 1 ? i + gw : i] - A[y > 0 ? i - gw : i]) * .5, o = i * 4, m = Math.abs(sx) + Math.abs(sy);
        if (m > mx) mx = m;
        bytes[o] = clamp8(128 + sx * 118); bytes[o + 1] = clamp8(128 + sy * 118); bytes[o + 2] = clamp8(128 + A[i] * 50); bytes[o + 3] = 255;
      }
      return mx;
    }

    /* fish: a spine that follows its head, a body wave, wakes that touch the water */
    const R0 = rng(2026);
    class Fish {
      constructor(kind) { const k = KINDS[kind]; this.k = kind; this.len = k.len * (.85 + R0() * .3); this.n = kind === "minnow" ? 6 : 12; this.base = k.speed * (.8 + R0() * .4); this.v = this.base; this.wake = k.wake; this.x = R0() * W; this.y = R0() * H; this.h = R0() * 6.283; this.ph = R0() * 6.283; this.seed = R0() * 100; this.J = []; this.reset(); this.cool = R0(); }
      reset() { this.J = []; for (let i = 0; i < this.n; i++) this.J.push([this.x - Math.cos(this.h) * i * this.len / (this.n - 1), this.y - Math.sin(this.h) * i * this.len / (this.n - 1)]); }
      steer(dt, t, env, tx, ty) {
        let turn = Math.sin(t * .37 + this.seed) * .35 + Math.sin(t * .11 + this.seed * 2.3) * .25, ax = 0, ay = 0;
        const m = this.k === "minnow" ? 30 : 90;
        if (this.x < -m) ax += 1; if (this.x > W + m) ax -= 1; if (this.y < -m) ay += 1; if (this.y > H + m) ay -= 1;
        const c = env.col;
        if (c && this.k !== "minnow" && this.x > c[0] - 40 && this.x < c[2] + 40 && this.y > c[1] && this.y < c[3]) ax += (this.x < (c[0] + c[2]) / 2 ? -1 : 1) * env.avoid;
        if (tx !== undefined) { const dx = tx - this.x, dy = ty - this.y, d = Math.hypot(dx, dy) || 1; ax += dx / d * 1.6; ay += dy / d * 1.6; if (this.k === "minnow") this.v = Math.min(95, Math.max(24, d * 1.6)); }
        else if (this.v !== this.base) this.v += (this.base - this.v) * Math.min(1, dt * 2);
        if (ax || ay) { let diff = Math.atan2(ay, ax) - this.h; diff = Math.atan2(Math.sin(diff), Math.cos(diff)); turn += diff * 1.7; }
        this.h += turn * dt;
        this.x += Math.cos(this.h) * this.v * dt; this.y += Math.sin(this.h) * this.v * dt;
        this.ph += dt * (3 + this.v * .06);
        const J = this.J, seg = this.len / (this.n - 1); J[0][0] = this.x; J[0][1] = this.y;
        for (let i = 1; i < this.n; i++) { const a = J[i - 1], b = J[i], dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1; b[0] = a[0] + dx / d * seg; b[1] = a[1] + dy / d * seg; }
        if (this.wake && !RM) { this.cool -= dt; if (this.cool < 0) { this.cool = .14; drop(this.x, this.y, this.len * .14, this.wake); } }
      }
    }
    let fish = [], school = null, pads = [], food = null, col = null;
    function populate() {
      const small = !FINE || W < 900;
      fish = [new Fish("kohaku"), new Fish("orange"), new Fish("blue")];
      if (!small) fish.push(new Fish("kohaku"), new Fish("blue"));
      const n = small ? 8 : 14; school = { x: W * .8, y: H * .3, h: 2.6, v: 46, list: [] };
      for (let i = 0; i < n; i++) { const f = new Fish("minnow"); f.ox = (R0() - .5) * 70; f.oy = (R0() - .5) * 46; f.x = school.x + f.ox; f.y = school.y + f.oy; f.reset(); school.list.push(f); }
      fish.sort((a, b) => a.len - b.len);
    }
    // lily pads sit in the margins, never over the words, so they wait until the column can be measured
    let padKey = "";
    function ensurePads() {
      if (!col || col[2] - col[0] < 60) return;
      const k = W + ":" + H + ":" + Math.round(col[0]) + ":" + Math.round(col[2]);
      if (k !== padKey) { padKey = k; placePads(); }
    }
    function placePads() {
      pads = [];
      const c = col, left = c[0], right = W - c[2], R = rng(77);
      const add = (x, y, s, kind) => pads.push({ x, y, s, kind, rot: R() * 6.283, ph: R() * 6.283 });
      if (!FINE || W < 900) { add(4, H * .84, 96, "pad"); add(W - 4, H * .2, 90, "lotus"); return; }
      if (right > 150) { add(W - right * .42, H * .2, Math.min(150, right * .9), "lotus"); add(W - right * .25, H * .55, 120, "pad"); add(W - right * .55, H * .86, 104, "pad"); }
      else { add(W + 20, H * .3, 140, "lotus"); add(W + 30, H * .75, 120, "pad"); }
      add(-34, H * .78, 150, "pad"); add(left * .35, H * .95, 96, "pad");
    }
    // a phone's address bar changes the height often: keep the fish, only rebuild the water
    let lastW = 0;
    function size() {
      W = innerWidth; H = innerHeight; sA = FINE ? Math.min(devicePixelRatio || 1, 1.5) : 1;
      bg.width = Math.round(W * sA); bg.height = Math.round(H * sA); bg.style.width = W + "px"; bg.style.height = H + "px";
      if (gB) { fxc.width = W; fxc.height = H; fxc.style.width = W + "px"; fxc.style.height = H + "px"; }
      alloc(); readCol();
      if (!fish.length || Math.abs(W - lastW) > 80) populate();
      lastW = W; padKey = ""; ensurePads(); T.dirty = true;
    }
    // col: where fish keep out. fade: where fish swim dimmer so the words and the side list stay easy to read
    let fade = null;
    function readCol() { const r = book.getBoundingClientRect(), n = nav.getBoundingClientRect(); col = [r.left, Math.max(0, r.top), r.right, Math.min(H, r.bottom)]; fade = [innerWidth > 900 && n.width ? Math.min(n.left - 16, r.left) : r.left, col[1], col[2], col[3]]; }

    /* geometry for the sprites */
    const verts = [];
    const v = (x, y, u, w, a) => verts.push(x, y, u, w, a);
    function strip(f, cellK, alpha, ox, oy, wig) {
      const [cx0, cy0, cw, chh] = CELL[cellK], J = f.J, n = f.n, half = f.len * (chh / 2) / cw, start = verts.length / 5;
      for (let i = 0; i < n; i++) {
        const a = J[Math.max(0, i - 1)], b = J[Math.min(n - 1, i + 1)];
        let tx = a[0] - b[0], ty = a[1] - b[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
        const nx = -ty, ny = tx, s = i / (n - 1), off = Math.sin(f.ph - s * 4.2) * half * wig * Math.pow(s, 1.3);
        const px = J[i][0] + nx * off + ox, py = J[i][1] + ny * off + oy, u = (cx0 + cw * (1 - s) + (i === 0 ? -.5 : i === n - 1 ? .5 : 0)) / AW;
        v(px + nx * half, py + ny * half, u, (cy0 + .5) / AH, alpha); v(px - nx * half, py - ny * half, u, (cy0 + chh - .5) / AH, alpha);
      }
      return [start, n * 2];
    }
    function quad(x, y, s, rot, cellK, alpha) {
      const [cx0, cy0, cw, chh] = CELL[cellK], c = Math.cos(rot) * s / 2, si = Math.sin(rot) * s / 2, start = verts.length / 5;
      v(x - c + si, y - si - c, cx0 / AW, cy0 / AH, alpha); v(x + c + si, y + si - c, (cx0 + cw) / AW, cy0 / AH, alpha); v(x - c - si, y - si + c, cx0 / AW, (cy0 + chh) / AH, alpha); v(x + c - si, y + si + c, (cx0 + cw) / AW, (cy0 + chh) / AH, alpha);
      return [start, 4];
    }
    let fishDraws = [], padDraws = [];
    function geometry(t) {
      verts.length = 0; fishDraws = []; padDraws = [];
      const all = school ? school.list.concat(fish) : fish;
      for (const f of all) fishDraws.push(strip(f, f.k + "S", f.k === "minnow" ? .14 : .2, 13, 17, f.k === "minnow" ? .5 : .32));
      for (const f of all) fishDraws.push(strip(f, f.k, f.k === "minnow" ? .78 : .97, 0, 0, f.k === "minnow" ? .5 : .32));
      for (const p of pads) { const bob = RM ? 0 : Math.sin(t * .5 + p.ph) * .04; padDraws.push(quad(p.x + 8, p.y + 10, p.s * .86, 0, "padS", .22)); padDraws.push(quad(p.x, p.y, p.s, p.rot + bob, p.kind, 1)); }
      return new Float32Array(verts);
    }
    function sprites(k, data, list) {
      const gl = k.gl, P = k.spr;
      gl.useProgram(P.p); gl.uniform2f(P.u.uV, W, H); gl.uniform1i(P.u.uT, 0);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, k.atlas);
      gl.bindBuffer(gl.ARRAY_BUFFER, k.vb); gl.bufferData(gl.ARRAY_BUFFER, data, gl.DYNAMIC_DRAW);
      gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 20, 0);
      gl.enableVertexAttribArray(P.aU); gl.vertexAttribPointer(P.aU, 2, gl.FLOAT, false, 20, 8);
      gl.enableVertexAttribArray(P.aA); gl.vertexAttribPointer(P.aA, 1, gl.FLOAT, false, 20, 16);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      for (const [s, n] of list) gl.drawArrays(gl.TRIANGLE_STRIP, s, n);
      gl.disable(gl.BLEND);
    }
    function scene(k, data, t, target, scale, withPads) {
      const gl = k.gl, fw = Math.round(W * scale), fh = Math.round(H * scale), F = k.fbo("fish", fw, fh);
      gl.bindFramebuffer(gl.FRAMEBUFFER, F.f); gl.viewport(0, 0, fw, fh); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      sprites(k, data, fishDraws);
      gl.bindFramebuffer(gl.FRAMEBUFFER, target ? target.f : null); gl.viewport(0, 0, fw, fh);
      const P = k.scene; gl.useProgram(P.p);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, k.wave); gl.uniform1i(P.u.uW, 0);
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, F.t); gl.uniform1i(P.u.uF, 1);
      gl.uniform2f(P.u.uV, W, H); gl.uniform2f(P.u.uG, gw, gh); gl.uniform1f(P.u.uS, scale); gl.uniform1f(P.u.uC, cell); gl.uniform1f(P.u.uT, t);
      gl.uniform4f(P.u.uK, fade[0], fade[1], fade[2], fade[3]); gl.uniform1f(P.u.uFade, .58);
      k.drawFull(P);
      if (withPads) sprites(k, data, padDraws);
    }
    function upWave(k) { const gl = k.gl; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, k.wave); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gw, gh, 0, gl.RGBA, gl.UNSIGNED_BYTE, bytes); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); }

    /* the words: a mirror of the visible text, drawn only where a ripple passes */
    const T = { cv: document.createElement("canvas"), sy: -1e9, M: 360, dirty: true, cache: new Map(), blocks: [], tex: null, idle: true };
    T.x = T.cv.getContext("2d");
    function blocks() { T.blocks = Array.from((book.querySelector(".lx-view:not([hidden])") || book).querySelectorAll(".lx-part > p, .lx-part > h3, .lx-head h2, .lx-head .lx-kicker, .lx-pull p")); }
    function measure(elm) {
      const out = [], sy = scrollY, sx = scrollX, range = document.createRange();
      const tw = document.createTreeWalker(elm, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && n.parentElement.closest(".lx-chip, .lx-vh") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT });
      let node;
      while ((node = tw.nextNode())) {
        const cs = getComputedStyle(node.parentElement), font = cs.fontStyle + " " + cs.fontWeight + " " + cs.fontSize + " " + cs.fontFamily;
        T.x.font = font; const mt = T.x.measureText("Hg"), asc = mt.fontBoundingBoxAscent;
        const re = /\S+/g, s = node.nodeValue; let m;
        while ((m = re.exec(s))) {
          range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length);
          const rs = range.getClientRects(); if (!rs.length) continue; const r = rs[0];
          out.push([m[0], r.left + sx, (asc ? r.top + asc : r.top + r.height * .8) + sy, font, cs.color, r.top + sy, r.bottom + sy]);
        }
      }
      return out;
    }
    function drawText() {
      const sy = scrollY, top = sy - T.M, bot = sy + H + T.M, w = W, h = H + 2 * T.M;
      if (T.cv.width !== w || T.cv.height !== h) { T.cv.width = w; T.cv.height = h; }
      const x = T.x; x.clearRect(0, 0, w, h); x.textBaseline = "alphabetic";
      if (!T.blocks.length) blocks();
      let lf = "", lc = "";
      for (const elm of T.blocks) {
        const r = elm.getBoundingClientRect(); if (r.bottom + sy < top || r.top + sy > bot) continue;
        let ws = T.cache.get(elm); if (!ws) { ws = measure(elm); T.cache.set(elm, ws); }
        for (const q of ws) { if (q[6] < top || q[5] > bot) continue; if (q[3] !== lf) { x.font = lf = q[3]; } if (q[4] !== lc) { x.fillStyle = lc = q[4]; } x.fillText(q[0], q[1] - scrollX, q[2] - top); }
      }
      T.sy = sy; T.dirty = false;
      const gl = gB; if (!T.tex) T.tex = ctxB.tex(); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, T.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, T.cv);
    }
    function fx(data, t, active) {
      const gl = gB;
      if (!active) { if (!T.idle) { gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); T.idle = true; } return; }
      if (T.dirty || Math.abs(scrollY - T.sy) > T.M * .7) drawText();
      T.idle = false;
      const S = ctxB.fbo("scene", W, H);
      scene(ctxB, data, t, S, 1, false);
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H);
      const P = ctxB.fx; gl.useProgram(P.p);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, ctxB.wave); gl.uniform1i(P.u.uW, 0);
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, S.t); gl.uniform1i(P.u.uS, 1);
      gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, T.tex); gl.uniform1i(P.u.uX, 2);
      gl.uniform2f(P.u.uV, W, H); gl.uniform2f(P.u.uG, gw, gh); gl.uniform1f(P.u.uC, cell); gl.uniform2f(P.u.uTS, T.cv.width, T.cv.height);
      gl.uniform2f(P.u.uO, 0, scrollY - T.sy + T.M); gl.uniform1f(P.u.uStr, 11); gl.uniform1f(P.u.uCa, .22);
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      ctxB.drawFull(P);
    }

    /* one frame */
    let running = false, last = 0, acc = 0, t0 = performance.now(), on = true, inView = false;
    function frame(now) {
      if (!running) return;
      requestAnimationFrame(frame);
      const dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
      const t = (now - t0) / 1000;
      acc += dt; let n = 0; while (acc > 1 / 60 && n < 3) { step(); acc -= 1 / 60; n++; }
      tick(dt, t);
      render(t, encode());
    }
    function tick(dt, t) {
      readCol(); ensurePads();
      const env = { col, avoid: .55 };
      if (food && performance.now() > food.until) food = null;
      for (const f of fish) f.steer(dt, t, env, food && (f.k === "kohaku" || f.k === "orange") ? food.x : undefined, food ? food.y : undefined);
      if (school) {
        const s = school; s.h += (Math.sin(t * .23) * .5 + Math.sin(t * .07 + 1) * .4) * dt;
        let ax = 0, ay = 0; if (s.x < 60) ax = 1; if (s.x > W - 60) ax = -1; if (s.y < 60) ay = 1; if (s.y > H - 60) ay = -1;
        if (ax || ay) { let d = Math.atan2(ay, ax) - s.h; d = Math.atan2(Math.sin(d), Math.cos(d)); s.h += d * 1.8 * dt; }
        s.x += Math.cos(s.h) * s.v * dt; s.y += Math.sin(s.h) * s.v * dt;
        const c = Math.cos(s.h), si = Math.sin(s.h);
        for (const f of s.list) f.steer(dt, t, { col: null, avoid: 0 }, s.x + f.ox * c - f.oy * si, s.y + f.ox * si + f.oy * c);
      }
    }
    function render(t, slope) {
      const data = geometry(t);
      upWave(ctxA); scene(ctxA, data, t, null, sA, true);
      if (gB) { upWave(ctxB); fx(data, t, slope > .045 && on && !RM); }
    }
    function still() { if (!A) return; tick(0, 0); render(0, encode()); }
    function sync() {
      const want = on && inView && !view.hidden && !document.hidden && !RM;
      if (want && !running) { running = true; last = performance.now(); requestAnimationFrame(frame); }
      else if (!want) running = false;
      if (RM && on && inView && !view.hidden) still();
    }
    function setOn(v) { on = v; read.classList.toggle("lx-off", !v); sync(); }

    /* input: the pointer stirs the water, a tap feeds the koi */
    let lx = 0, ly = 0, lt = 0;
    read.addEventListener("pointermove", e => { if (e.pointerType !== "mouse" || RM || !on) return; const now = performance.now(), sp = Math.hypot(e.clientX - lx, e.clientY - ly) / Math.max(8, now - lt); lx = e.clientX; ly = e.clientY; lt = now; if (sp > .05) drop(e.clientX, e.clientY, 20, Math.min(1.15, sp * .8)); }, { passive: true });
    read.addEventListener("pointerdown", e => { if (RM || !on) return; drop(e.clientX, e.clientY, 30, 2.2); food = { x: e.clientX, y: e.clientY, until: performance.now() + 4500 }; }, { passive: true });

    size(); blocks();
    const invalidate = () => { T.cache.clear(); T.blocks = []; T.dirty = true; };
    if ("ResizeObserver" in window) new ResizeObserver(() => { invalidate(); readCol(); }).observe(book);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(invalidate);
    addEventListener("resize", () => { size(); invalidate(); if (RM) still(); });
    document.addEventListener("visibilitychange", sync);
    new MutationObserver(sync).observe(view, { attributes: true, attributeFilter: ["hidden"] });
    if ("IntersectionObserver" in window) new IntersectionObserver(es => { inView = es[es.length - 1].isIntersecting; sync(); }).observe(read);
    else { inView = true; sync(); }
    bg.addEventListener("webglcontextlost", e => { e.preventDefault(); running = false; read.classList.add("lx-nopond"); });
    return { setOn, invalidate, sync };
  }
  try { pond = Pond(); } catch (e) { pond = null; }
  const pondBtn = $("lxPondBtn");
  let pondOn = getK("mfd-lx-pond", "on") !== "off";
  if (!pond) { read.classList.add("lx-nopond"); waterBtn.textContent = "still water (the pond needs WebGL)"; waterBtn.disabled = true; if (pondBtn) { pondBtn.disabled = true; pondBtn.setAttribute("aria-pressed", "false"); } }
  const applyPond = () => { if (!pond) return; pond.setOn(pondOn); waterBtn.textContent = pondOn ? "still water" : "wake the pond"; if (pondBtn) pondBtn.setAttribute("aria-pressed", String(pondOn)); };
  const togglePond = () => { pondOn = !pondOn; setK("mfd-lx-pond", pondOn ? "on" : "off"); applyPond(); };
  waterBtn.addEventListener("click", togglePond); if (pondBtn) pondBtn.addEventListener("click", togglePond);
  applySize(); applyPond();

  /* ---------- hero life: sky, window art, a short glitch on arrival ---------- */
  const sky = Sky(skyCv, hero);
  let heroOn = false, heroIn = true, lastSky = 0, lastArt = 0, intro = !RM;
  const ht0 = performance.now();
  function heroFrame(now) {
    if (!heroOn) return;
    requestAnimationFrame(heroFrame);
    const t = (now - ht0) / 1000;
    if (now - lastSky > 55) { sky.draw(t); lastSky = now; }
    if (now - lastArt > 90) { heroArts.forEach(a => a.draw(t)); lastArt = now; }
  }
  function heroSync() {
    const want = heroIn && !view.hidden && !document.hidden && !RM;
    if (want && !heroOn) { heroOn = true; requestAnimationFrame(heroFrame); } else if (!want) heroOn = false;
  }
  function arrive() {
    setTop(); sky.size(); layout();
    if (RM) { sky.draw(3); heroArts.forEach(a => a.draw(3)); return; }
    if (!intro || gridMode) { intro = false; return; }
    intro = false;
    const W = hero.getBoundingClientRect().width, H = hero.getBoundingClientRect().height - 32, R = rng(9);
    wins.forEach(o => { o.el.style.left = (W / 2 - o.w / 2 + (R() - .5) * 90) + "px"; o.el.style.top = (H / 2 - o.h / 2 + (R() - .5) * 60) + "px"; });
    void desk.offsetWidth; desk.classList.add("lx-intro");
    wins.forEach(o => { o.el.style.left = o.x + "px"; o.el.style.top = o.y + "px"; });
    let k = 0; const g = setInterval(() => { title(titleCv, ["WHERE MONEY", "IS HEADING"], Math.min(W * .5, 680), k < 7 ? 1 - k / 7 : 0); if (++k > 7) clearInterval(g); }, 70);
    setTimeout(() => desk.classList.remove("lx-intro"), 900);
  }
  let arrived = false;
  const onShow = () => { if (view.hidden) return; if (!arrived) { arrived = true; arrive(); } else { setTop(); } heroSync(); if (pond) pond.sync(); };
  new MutationObserver(onShow).observe(view, { attributes: true, attributeFilter: ["hidden"] });
  document.addEventListener("visibilitychange", heroSync);
  if ("IntersectionObserver" in window) new IntersectionObserver(es => { heroIn = es[es.length - 1].isIntersecting; heroSync(); }).observe(hero);
  addEventListener("resize", () => { if (view.hidden) return; setTop(); sky.size(); layout(); if (RM) { sky.draw(3); heroArts.forEach(a => a.draw(3)); } });
  // a fine grain for the screen glass
  (() => { const g = $("lxGrain"); if (!g) return; const c = document.createElement("canvas"); c.width = c.height = 96; const x = c.getContext("2d"), im = x.createImageData(96, 96); for (let i = 0; i < im.data.length; i += 4) { const v = Math.random() * 255 | 0; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } x.putImageData(im, 0, 0); g.style.backgroundImage = "url(" + c.toDataURL() + ")"; })();
  decideGrid(); setTop();
  onShow();
})();
