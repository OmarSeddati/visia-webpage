/* ============================================================
   orb.js — Animation orbe (optionnel canvas particules)
   L'orbe principale est en CSS pur (hero.css).
   Ce module ajoute un effet de particules flottantes autour.
   ============================================================ */

export function initOrb() {
  const wrapper = document.querySelector('.orb-wrapper');
  if (!wrapper) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none;';
  wrapper.style.position = 'relative';
  wrapper.appendChild(canvas);

  const ctx = canvas.getContext('2d');
  let particles = [];
  let animId;

  function resize() {
    const rect = wrapper.getBoundingClientRect();
    canvas.width = rect.width * devicePixelRatio;
    canvas.height = rect.height * devicePixelRatio;
    ctx.scale(devicePixelRatio, devicePixelRatio);
  }

  function createParticles() {
    const count = 20;
    const w = canvas.width / devicePixelRatio;
    const h = canvas.height / devicePixelRatio;
    const cx = w / 2;
    const cy = h / 2;
    particles = [];

    for (let i = 0; i < count; i++) {
      const angle = Math.random() * Math.PI * 2;
      const radius = 60 + Math.random() * 80;
      particles.push({
        x: cx + Math.cos(angle) * radius,
        y: cy + Math.sin(angle) * radius,
        size: 1.5 + Math.random() * 2.5,
        speedX: (Math.random() - 0.5) * 0.3,
        speedY: (Math.random() - 0.5) * 0.3,
        opacity: 0.15 + Math.random() * 0.25,
        hue: Math.random() > 0.5 ? 270 : 190  // violet or cyan
      });
    }
  }

  function draw() {
    const w = canvas.width / devicePixelRatio;
    const h = canvas.height / devicePixelRatio;
    ctx.clearRect(0, 0, w, h);

    particles.forEach(p => {
      p.x += p.speedX;
      p.y += p.speedY;

      // Soft boundary bounce
      const cx = w / 2;
      const cy = h / 2;
      const dx = p.x - cx;
      const dy = p.y - cy;
      const dist = Math.sqrt(dx * dx + dy * dy);
      if (dist > w * 0.45) {
        p.speedX *= -0.8;
        p.speedY *= -0.8;
      }

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
      ctx.fillStyle = p.hue === 270
        ? `rgba(180, 100, 255, ${p.opacity})`
        : `rgba(0, 212, 255, ${p.opacity})`;
      ctx.fill();
    });

    animId = requestAnimationFrame(draw);
  }

  resize();
  createParticles();
  draw();

  window.addEventListener('resize', () => {
    resize();
    createParticles();
  });
}
