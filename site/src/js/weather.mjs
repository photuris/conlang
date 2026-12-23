// Rain on a dot-matrix screen. What you see depends on how you know.

const PALE = 'oklch(0.9 0.03 230)';
const HUES = {
  a: 'oklch(0.82 0.14 70)',
  e: 'oklch(0.84 0.16 126)',
  i: 'oklch(0.76 0.16 350)',
  o: 'oklch(0.8 0.12 203)',
  u: 'oklch(0.74 0.14 290)',
};
const FPS = 24;
const still = matchMedia('(prefers-reduced-motion: reduce)');

// The same city every time, without storing it.
function seeded(seed) {
  let s = seed;

  return () => {
    s = (s * 16807) % 2147483647;

    return s / 2147483647;
  };
}

export class Weather {
  constructor(canvas, { cell = 6, shelter = null, dry = null } = {}) {
    Object.assign(this, { canvas, cell, shelter, dry });
    this.ctx = canvas.getContext('2d');
    this.state = { source: 'o', denial: '', where: 'rain' };
    this.drops = [];
    this.rings = [];
    this.tick = 0;
    this.visible = false;
    new ResizeObserver(() => this.resize()).observe(canvas.parentElement);
    new IntersectionObserver(([entry]) => {
      this.visible = entry.isIntersecting;
      if (this.visible) this.run();
    }).observe(canvas);
    still.addEventListener('change', () => this.run());
    this.resize();
  }

  resize() {
    const { width, height } = this.canvas.parentElement
      .getBoundingClientRect();
    this.w = Math.max(1, Math.ceil(width / this.cell));
    this.h = Math.max(1, Math.ceil(height / this.cell));
    this.canvas.width = this.w;
    this.canvas.height = this.h;
    this.canvas.style.width = `${this.w * this.cell}px`;
    this.canvas.style.height = `${this.h * this.cell}px`;
    this.ground = this.h - Math.max(5, Math.round(this.h * 0.12));
    this.reshelter();
    this.drawCity();
    this.settle();
  }

  /** Learn which dots are covered, so rain can land on the letters. */
  reshelter() {
    this.quiet = this.dry?.(this) ?? [];
    const mask = this.shelter?.(this);
    this.solid = mask
      ? mask.getContext('2d').getImageData(0, 0, this.w, this.h).data
      : null;
  }

  covered(x, y) {
    return this.solid?.[(Math.floor(y) * this.w + Math.floor(x)) * 4 + 3] > 90;
  }

  /** Text sits here, so keep bright dots out. */
  hushed(x, y) {
    return this.quiet.some(
      (box) => x >= box.x && x < box.right && y >= box.y && y < box.bottom,
    );
  }

  set(state) {
    this.state = state;
    this.drops = [];
    this.rings = [];
    this.settle();
  }

  /** Run far enough ahead that a still frame looks like weather. */
  settle() {
    this.ctx.clearRect(0, 0, this.w, this.h);
    for (let i = 0; i < 50; i += 1) this.draw();
    this.run();
  }

  run() {
    if (this.running || !this.visible || still.matches) return;
    this.running = true;
    let last = 0;
    const step = (now) => {
      if (!this.visible || still.matches) {
        this.running = false;

        return;
      }
      if (now - last > 1000 / FPS) {
        last = now;
        this.draw();
      }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  dot(x, y, colour, alpha = 1, w = 1, h = 1) {
    this.ctx.globalAlpha = alpha;
    this.ctx.fillStyle = colour;
    this.ctx.fillRect(Math.floor(x), Math.floor(y), w, h);
  }

  drawCity() {
    this.skyline = document.createElement('canvas');
    this.skyline.width = this.w;
    this.skyline.height = this.h;
    const ctx = this.skyline.getContext('2d');
    const next = seeded(20261223);
    for (let x = -2; x < this.w;) {
      const wide = 7 + Math.floor(next() * 12);
      const tall = Math.floor((0.12 + next() * 0.34) * this.h);
      const top = this.ground - tall;
      ctx.fillStyle = `oklch(${0.24 + next() * 0.06} 0.05 275)`;
      ctx.fillRect(x, top, wide, tall);
      for (let wy = top + 2; wy < this.ground - 2; wy += 3) {
        for (let wx = x + 2; wx < x + wide - 1; wx += 2) {
          const [lit, hue, glow] = [next() < 0.2, next(), next()];
          if (lit && !this.hushed(wx, wy)) {
            ctx.fillStyle = Object.values(HUES)[Math.floor(hue * 5)];
            ctx.globalAlpha = 0.35 + glow * 0.5;
            ctx.fillRect(wx, wy, 1, 1);
            ctx.globalAlpha = 1;
          }
        }
      }
      x += wide + (next() < 0.3 ? 2 : 0);
    }
  }

  draw() {
    const { ctx, w, h, state } = this;
    const { source, denial, where } = state;
    this.tick += 1;
    // Static needs no more than eight frames a second.
    if (where === 'knowing' && this.tick % 3) return;
    if (source === 'i' && where === 'rain') {
      ctx.globalCompositeOperation = 'destination-out';
      this.dot(0, 0, '#000', 0.09, w, h);
      ctx.globalCompositeOperation = 'source-over';
    }
    else {
      ctx.clearRect(0, 0, w, h);
    }
    ctx.globalAlpha = 1;
    ctx.drawImage(this.skyline, 0, 0);
    if (denial && where === 'knowing') this.fog(denial);
    else if (source === 'e') this.signal(denial);
    else if (source === 'u') this.traces(denial);
    else {
      this.sky(denial);
      if (source === 'a') this.redact();
    }
    ctx.globalAlpha = 1;
  }

  sky(denial) {
    if (denial === 'a' || denial === 'e') this.stars();
    if (denial === 'u') this.clouds();
    if (denial === 'i') this.beam();
    const amount = { '': 0.55, e: 0.03 }[denial] ?? 0;
    this.rain(Math.round(this.w * amount));
    if (denial === 'e') this.puddles(0.1);
    if (denial === '' || denial === 'e') this.wet();
  }

  /** The street mirrors the lights, a row at a time. */
  wet() {
    for (let row = 0; row < this.h - this.ground; row += 1) {
      const from = this.ground - 2 - row * 3;
      const sway = Math.round(Math.sin(row * 1.3 + this.tick / 9));
      this.ctx.globalAlpha = 0.75 - row * 0.03;
      this.ctx.drawImage(
        this.skyline,
        0, from, this.w, 1,
        sway, this.ground + row, this.w, 1,
      );
    }
  }

  rain(target) {
    const slow = this.state.source === 'i';
    const colour = slow ? HUES.i : PALE;
    if (this.drops.length < target) {
      this.drops.push({
        x: Math.random() * this.w,
        y: -Math.random() * this.h * 0.5,
        v: (0.7 + Math.random() * 0.6) * (slow ? 0.6 : 1.9),
        long: 2 + Math.floor(Math.random() * 4),
      });
      if (this.drops.length < target) this.rain(target);
    }
    this.drops.forEach((drop) => {
      const from = drop.y;
      drop.y += drop.v;
      let hit = drop.y >= this.ground ? this.ground : null;
      for (let y = Math.max(0, from); y < drop.y && hit === null; y += 1) {
        if (this.covered(drop.x, y)) hit = Math.floor(y);
      }
      if (hit !== null) {
        this.dot(drop.x - 1, hit - 1, colour, 0.8);
        this.dot(drop.x + 1, hit - 1, colour, 0.8);
        if (hit === this.ground) this.ring(drop.x);
        drop.x = Math.random() * this.w;
        drop.y = -Math.random() * 12;

        return;
      }
      for (let i = 0; i < drop.long; i += 1) {
        if (!this.hushed(drop.x, drop.y - i)) {
          this.dot(drop.x, drop.y - i, colour, 0.8 * (1 - i / drop.long));
        }
      }
    });
    this.drawRings(colour);
  }

  ring(x) {
    if (this.rings.length < 40) {
      const deep = this.h - this.ground;
      this.rings.push({ x, y: this.ground + Math.random() * deep, r: 0 });
    }
  }

  drawRings(colour) {
    this.rings.forEach((ring) => {
      ring.r += 0.4;
      const alpha = 0.9 - ring.r / 8;
      this.dot(ring.x - ring.r, ring.y, colour, alpha);
      this.dot(ring.x + ring.r, ring.y, colour, alpha);
      this.dot(ring.x - ring.r / 2, ring.y - ring.r / 3, colour, alpha);
      this.dot(ring.x + ring.r / 2, ring.y - ring.r / 3, colour, alpha);
    });
    this.rings = this.rings.filter((ring) => ring.r < 6);
  }

  puddles(chance) {
    if (Math.random() < chance) this.ring(Math.random() * this.w);
  }

  stars() {
    const next = seeded(7);
    for (let i = 0; i < this.w * 0.5; i += 1) {
      const [x, y, size] = [next() * this.w, next() * this.h * 0.6, next()];
      const blink = 0.5 + 0.4 * Math.sin(this.tick / 14 + size * 60);
      if (!this.overCity(x, y)) this.dot(x, y, PALE, blink * size);
    }
    const [mx, my, r] = [this.w * 0.78, this.h * 0.22, 8];
    for (let y = -r; y <= r; y += 1) {
      for (let x = -r; x <= r; x += 1) {
        const lit = x * x + y * y < r * r
          && (x - 5) ** 2 + (y + 2) ** 2 > 40;
        if (lit) this.dot(mx + x, my + y, HUES.u, 0.95);
      }
    }
  }

  overCity(x, y) {
    if (!this.cityData) this.cityData = new WeakMap();
    if (!this.cityData.has(this.skyline)) {
      this.cityData.set(this.skyline, this.skyline.getContext('2d')
        .getImageData(0, 0, this.w, this.h).data);
    }

    return this.cityData.get(this.skyline)[
      (Math.floor(y) * this.w + Math.floor(x)) * 4 + 3
    ] > 0;
  }

  clouds() {
    const deep = this.h * 0.3;
    for (let x = 0; x < this.w; x += 1) {
      const low = deep * (0.55 + 0.25 * Math.sin(x / 9 + this.tick / 60)
        + 0.2 * Math.sin(x / 4 - this.tick / 45));
      for (let y = 0; y < low; y += 1) {
        const edge = 1 - y / low;
        this.dot(x, y, HUES.u, 0.12 + 0.4 * edge * ((x + y) % 2));
      }
    }
  }

  beam() {
    const [x, top] = [this.w * 0.5, this.h * 0.12];
    this.dot(x - 3, top - 2, HUES.i, 1, 7, 2);
    const on = this.tick % 37 > 3;
    for (let y = top; y < this.ground && on; y += 1) {
      const half = 3 + (y - top) * 0.55;
      for (let dx = -half; dx < half; dx += 1) {
        const column = Math.floor(dx * 7919) % 11;
        const drop = (y - this.tick + column * 5) % 9;
        const lit = y % 2 && Math.abs(drop) < 2;
        this.dot(x + dx, y, HUES.i, lit ? 0.75 : 0.05);
      }
    }
  }

  signal(denial) {
    const [mast, top] = [Math.floor(this.w * 0.2), Math.floor(this.h * 0.34)];
    this.dot(mast, top, PALE, 0.9, 1, this.ground - top);
    for (let y = top + 3; y < this.ground; y += 4) {
      this.dot(mast - 1, y, PALE, 0.6, 3, 1);
    }
    this.dot(mast, top - 1, HUES.a, this.tick % 24 < 12 ? 1 : 0.2);
    for (let ring = 0; ring < 5; ring += 1) {
      const r = ((this.tick / 2 + ring * 14) % 70) + 3;
      for (let a = -0.7; a < 0.7; a += 0.7 / r) {
        this.dot(
          mast + r * Math.cos(a),
          top + r * Math.sin(a),
          HUES.e,
          Math.max(0, 0.7 - r / 80),
        );
      }
    }
    const [from, middle] = [Math.floor(this.w * 0.42), this.h * 0.3];
    for (let x = from; x < this.w - 4; x += 1) {
      const along = (x - from) / (this.w - from);
      const size = {
        '': 0.5 + 0.5 * Math.sin(x * 1.7), a: 0.06, e: 1 - along, u: along,
        i: Math.floor(x / 9) % 2,
      }[denial];
      const wave = Math.sin(x / 1.6 - this.tick / 2) * size * this.h * 0.14;
      this.dot(x, middle + wave, HUES.e, 0.95);
      this.dot(x, middle - wave / 2, HUES.e, 0.35);
    }
  }

  traces(denial) {
    const chance = { '': 1, a: 0, e: 0.12, i: 0, u: 0 }[denial];
    if (denial === 'u') this.clouds();
    if (denial === 'i') this.dot(0, this.ground, HUES.i, 0.5, this.w, 1);
    for (let i = 0; i < 5; i += 1) this.puddles(chance);
    if (denial === '' || denial === 'e') this.wet();
    this.drawRings(PALE);
  }

  redact() {
    const bars = [[0.05, 0.62], [0.24, 0.9], [0.43, 0.74], [0.62, 0.95]];
    bars.forEach(([top, wide], i) => {
      const x = i % 2 ? this.w * (1 - wide) : 0;
      this.dot(x, this.h * top, HUES.a, 1, this.w * wide, this.h * 0.13);
    });
  }

  fog(denial) {
    const thin = denial === 'u' ? (this.tick / 3) % this.w : -1;
    for (let y = 0; y < this.h; y += 1) {
      for (let x = 0; x < this.w; x += 1) {
        if (Math.random() < 0.6 && Math.abs(x - thin) > 3) {
          const deep = denial === 'e' ? Math.min(1, this.tick / 90) : 1;
          this.dot(x, y, PALE, Math.random() * 0.42 * deep);
        }
      }
    }
    if (denial === 'i') this.beam();
  }
}
