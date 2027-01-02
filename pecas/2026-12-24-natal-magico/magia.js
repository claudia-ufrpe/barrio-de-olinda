// Cena mágica: fita de luz dourada, poeira dourada. Tudo depende só do tempo (s).
function magia({ W, H, fita, evita }) {
  const rnd = (() => { let a = 91; return () => ((a = (a * 16807) % 2147483647) / 2147483647); })();
  const c = document.querySelector("canvas"); c.width = W; c.height = H;
  const x = c.getContext("2d"), TAU = Math.PI * 2;
  const brilho = (cor) => { const k = document.createElement("canvas"); k.width = k.height = 64; const g = k.getContext("2d");
    const r = g.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, `rgba(${cor},1)`); r.addColorStop(.16, `rgba(${cor},.75)`); r.addColorStop(.42, `rgba(${cor},.16)`); r.addColorStop(1, `rgba(${cor},0)`);
    g.fillStyle = r; g.fillRect(0, 0, 64, 64); return k; };
  const ouro = brilho("255,205,120"), claro = brilho("255,244,222"), brasa = brilho("255,120,70");
  // curva suave pelos pontos (Catmull-Rom)
  const ponto = (s) => { const n = fita.length - 3, u = Math.min(.9999, Math.max(0, s)) * n, i = Math.floor(u), f = u - i, [a, b, d, e] = fita.slice(i, i + 4);
    return [0, 1].map((k) => .5 * (2 * b[k] + (d[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * f * f + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * f * f * f)); };
  const onda = (s, t, q) => { const p = ponto(s), a = ponto(s + .004), b = ponto(s - .004); let nx = -(a[1] - b[1]), ny = a[0] - b[0]; const l = Math.hypot(nx, ny) || 1;
    const larg = 42 * Math.sin(Math.PI * Math.min(1, s * 1.02)) * (.45 + .55 * Math.sin(s * 9 - t * .9)); // a fita torce como tecido
    const o = 16 * Math.sin(s * 7 - t * 1.1) + 7 * Math.sin(s * 17 - t * 1.7) + q * larg; return [p[0] + nx / l * o, p[1] + ny / l * o]; };
  const graos = Array.from({ length: 520 }, () => ({ s: rnd(), v: .035 + rnd() * .03, q: (rnd() + rnd() + rnd() - 1.5) * 1.9, r: 2 + rnd() ** 3 * 11, f: rnd() * TAU, w: 1.5 + rnd() * 3 }));
  const poeira = Array.from({ length: Math.round(W * H / 26000) }, () => { const z = rnd(); return { x: rnd() * W, y: rnd() * H, z, r: 3 + z ** 3 * 13, v: 26 + z * 62, a: 10 + rnd() * 26, f: rnd() * TAU, w: .3 + rnd() * .5 }; });
  return (t) => {
    x.clearRect(0, 0, W, H); x.globalCompositeOperation = "lighter";
    for (let k = 0; k < 26; k++) { const q = k / 12.5 - 1; x.beginPath();
      for (let i = 0; i <= 90; i++) { const p = onda(i / 90, t, q); i ? x.lineTo(...p) : x.moveTo(...p); }
      const g = x.createLinearGradient(fita[1][0], fita[1][1], fita.at(-2)[0], fita.at(-2)[1]);
      g.addColorStop(0, "rgba(255,120,60,0)"); g.addColorStop(.3, "rgba(255,150,80,.07)"); g.addColorStop(.72, "rgba(255,205,125,.12)"); g.addColorStop(1, "rgba(255,240,200,0)");
      x.strokeStyle = g; x.lineWidth = Math.abs(q) > .95 ? 2.4 : 6; x.stroke(); }
    for (const p of graos) { const s = (p.s + p.v * t) % 1, [a, b] = onda(s, t, p.q); const r = p.r * 1.9;
      x.globalAlpha = Math.sin(Math.PI * s) ** .7 * (.35 + .65 * Math.sin(t * p.w + p.f) ** 2); x.drawImage(p.r > 6 ? claro : ouro, a - r, b - r, r * 2, r * 2); }
    for (const p of poeira) { const y = H + 20 - (p.y + p.v * .5 * t) % (H + 40), a = p.x + p.a * Math.sin(t * p.w + p.f), r = p.r;
      let al = (.3 + .5 * (1 - p.z)) * (.7 + .3 * Math.sin(t * 2 * p.w + p.f));
      for (const [l, tp, rr, bt] of evita) if (a > l && a < rr && y > tp && y < bt) al *= .3; // texto e rostos sempre limpos
      x.globalAlpha = al; x.drawImage(ouro, a - r, y - r, r * 2, r * 2); }
    x.globalAlpha = 1;
    const g = document.querySelector(".grao"); if (g) { const n = Math.floor(t * 12); g.style.backgroundPosition = `${(n * 173) % 512}px ${(n * 311) % 512}px`; }
  };
}
