/* ============================================================
   app.js — Point d'entrée, initialise tous les modules
   ============================================================ */

import { initScrollAnimator } from './scroll-animator.js';
import { initCounter } from './counter.js';
import { initMobileMenu } from './mobile-menu.js';
import { initNavHighlighter } from './nav-highlighter.js';
import { initOrb } from './orb.js';
import { initConsentBanner } from './consent-banner.js';

document.addEventListener('DOMContentLoaded', () => {
  initScrollAnimator();
  initCounter();
  initMobileMenu();
  initNavHighlighter();
  initOrb();
  initConsentBanner();
});
