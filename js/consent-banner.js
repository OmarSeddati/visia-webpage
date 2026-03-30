/* ============================================================
   consent-banner.js — Bandeau RGPD avec localStorage
   ============================================================ */

export function initConsentBanner() {
  const banner = document.getElementById('consent-banner');
  const acceptBtn = document.getElementById('consent-accept');
  const refuseBtn = document.getElementById('consent-refuse');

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
