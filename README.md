# VisIA — Site vitrine

Site web de présentation de **VisIA**, une application mobile d'assistance visuelle intelligente destinée aux personnes malvoyantes. L'app utilise l'IA et la commande vocale pour décrire l'environnement en temps réel via des lunettes connectées ou la caméra du smartphone.

**Production :** [visia.fr](https://visia.fr)

## Stack technique

- HTML5 sémantique, CSS3, JavaScript vanilla (ES6 modules)
- Aucun framework, aucune dépendance externe
- Police DM Sans auto-hébergée (compatibilité Brave / anti-trackers)
- Design system glass-morphism (violet / cyan / rose)

## Structure du projet

```
├── index.html                  # Page principale (FR)
├── en/                         # Version anglaise
│   ├── index.html
│   ├── legal-notice.html
│   └── privacy-policy.html
├── confidentialite.html        # Politique de confidentialité (FR)
├── mentions-legales.html       # Mentions légales (FR)
├── css/
│   ├── tokens.css              # Design tokens
│   ├── base.css                # Reset, typographie, accessibilité
│   ├── layout.css              # Grilles, breakpoints responsive
│   ├── components.css          # Boutons, cartes glass, badges
│   ├── animations.css          # Keyframes, scroll-reveal
│   ├── fonts.css               # @font-face
│   └── sections/               # Styles par section (header, hero, features…)
├── js/
│   ├── app.js                  # Point d'entrée, init des modules
│   ├── scroll-animator.js      # Animations au scroll (IntersectionObserver)
│   ├── counter.js              # Animation compteurs statistiques
│   ├── mobile-menu.js          # Menu hamburger + focus trap
│   ├── nav-highlighter.js      # Surlignage navigation active
│   ├── orb.js                  # Animation particules Canvas
│   └── consent-banner.js       # Bandeau RGPD
├── assets/
│   ├── logo/                   # Logo SVG
│   ├── icons/                  # Icônes fonctionnalités (SVG)
│   ├── fonts/                  # DM Sans (WOFF2)
│   ├── témoins/                # Avatars témoignages
│   ├── demo/                   # Vidéo démo
│   └── mockup/                 # Mockup téléphone
├── dist/
│   └── styles.css              # CSS concaténé (production)
├── build.sh                    # Script de build CSS
├── robots.txt
└── sitemap.xml
```

## Build

Concaténer les fichiers CSS pour la production :

```bash
./build.sh
```

Le fichier généré est `dist/styles.css`.

## Fonctionnalités du site

- **Bilingue** — français et anglais
- **Responsive** — mobile-first, breakpoints à 640 / 768 / 1024 / 1280 px
- **Accessible** — skip link, ARIA, hiérarchie de titres, `prefers-reduced-motion`
- **SEO** — sitemap, robots.txt, Open Graph, Schema.org
- **RGPD** — bandeau de consentement avec localStorage

## Sections

Hero avec mockup interactif · 8 cartes fonctionnalités · Vidéo démo · Schéma d'architecture · Compteurs statistiques · Témoignages · FAQ · Contact

## Déploiement

Site statique, compatible avec tout hébergeur (Netlify, Vercel, GitHub Pages, etc.).
