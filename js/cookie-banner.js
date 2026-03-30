/* ============================================================
   cookie-banner.js — Bandeau RGPD avec localStorage
   ============================================================ */

export function initCookieBanner() {
  const banner = document.getElementById('cookie-banner');
  const acceptBtn = document.getElementById('cookie-accept');
  const refuseBtn = document.getElementById('cookie-refuse');

  if (!banner || !acceptBtn || !refuseBtn) return;

  // Ne pas afficher si déjà répondu
  if (localStorage.getItem('cookie-consent') !== null) return;

  banner.hidden = false;

  acceptBtn.addEventListener('click', () => {
    localStorage.setItem('cookie-consent', 'accepted');
    banner.hidden = true;
  });

  refuseBtn.addEventListener('click', () => {
    localStorage.setItem('cookie-consent', 'refused');
    banner.hidden = true;
  });
}
