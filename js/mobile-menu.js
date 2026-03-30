/* ============================================================
   mobile-menu.js — Hamburger toggle + focus trap + Escape
   ============================================================ */

export function initMobileMenu() {
  const hamburger = document.querySelector('.nav-hamburger');
  const menu = document.getElementById('nav-menu');
  if (!hamburger || !menu) return;

  function openMenu() {
    hamburger.setAttribute('aria-expanded', 'true');
    menu.classList.add('menu-open');
  }

  function closeMenu() {
    hamburger.setAttribute('aria-expanded', 'false');
    menu.classList.remove('menu-open');
  }

  function isOpen() {
    return hamburger.getAttribute('aria-expanded') === 'true';
  }

  hamburger.addEventListener('click', () => {
    isOpen() ? closeMenu() : openMenu();
  });

  // Close on Escape
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isOpen()) {
      closeMenu();
      hamburger.focus();
    }
  });

  // Close on click outside
  document.addEventListener('click', (e) => {
    if (isOpen() && !menu.contains(e.target) && !hamburger.contains(e.target)) {
      closeMenu();
    }
  });

  // Close on nav link click (mobile)
  menu.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
      if (isOpen()) closeMenu();
    });
  });
}
