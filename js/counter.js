/* ============================================================
   counter.js — Animation count-up des stats
   ============================================================ */

function easeOutExpo(t) {
  return t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
}

function animateCounter(el) {
  const target = parseInt(el.dataset.target, 10);
  const prefix = el.dataset.prefix || '';
  const suffix = el.dataset.suffix || '';
  const duration = 2000;
  const start = performance.now();

  function update(now) {
    const elapsed = now - start;
    const progress = Math.min(elapsed / duration, 1);
    const value = Math.round(easeOutExpo(progress) * target);
    el.textContent = prefix + value + suffix;

    if (progress < 1) {
      requestAnimationFrame(update);
    }
  }

  requestAnimationFrame(update);
}

export function initCounter() {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const statsSection = document.getElementById('stats');
  if (!statsSection) return;

  const numbers = statsSection.querySelectorAll('.stat-number');

  if (reducedMotion) {
    numbers.forEach(el => {
      const prefix = el.dataset.prefix || '';
      const suffix = el.dataset.suffix || '';
      el.textContent = prefix + el.dataset.target + suffix;
    });
    return;
  }

  let triggered = false;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && !triggered) {
          triggered = true;
          numbers.forEach(el => animateCounter(el));
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.3 }
  );

  observer.observe(statsSection);
}
