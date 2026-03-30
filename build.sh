#!/bin/bash
# ============================================================
# build.sh — Concatène les CSS en un seul fichier pour la prod
# Usage: ./build.sh
# Produit: dist/styles.css (tous les CSS concaténés)
# ============================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DIST_DIR="$SCRIPT_DIR/dist"

mkdir -p "$DIST_DIR"

echo "/* VisIA Landing Page — CSS concaténé (généré par build.sh) */" > "$DIST_DIR/styles.css"
echo "/* $(date -Iseconds) */" >> "$DIST_DIR/styles.css"
echo "" >> "$DIST_DIR/styles.css"

# Ordre d'import identique à index.html
CSS_FILES=(
  "css/fonts.css"
  "css/tokens.css"
  "css/base.css"
  "css/layout.css"
  "css/components.css"
  "css/animations.css"
  "css/sections/header.css"
  "css/sections/hero.css"
  "css/sections/features.css"
  "css/sections/demo.css"
  "css/sections/architecture.css"
  "css/sections/stats.css"
  "css/sections/about.css"
  "css/sections/faq.css"
  "css/sections/testimonials.css"
  "css/sections/contact.css"
  "css/sections/footer.css"
  "css/sections/consent-banner.css"
)

for file in "${CSS_FILES[@]}"; do
  echo "/* === $file === */" >> "$DIST_DIR/styles.css"
  cat "$SCRIPT_DIR/$file" >> "$DIST_DIR/styles.css"
  echo "" >> "$DIST_DIR/styles.css"
done

# Compter les lignes
LINES=$(wc -l < "$DIST_DIR/styles.css")
echo "Build terminé : dist/styles.css ($LINES lignes)"
echo ""
echo "Pour utiliser en prod, remplacez les 17 <link> CSS dans index.html par :"
echo '  <link rel="stylesheet" href="dist/styles.css">'
