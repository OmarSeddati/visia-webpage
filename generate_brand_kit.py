#!/usr/bin/env python3
"""
Génère le Brand Kit VisIA en format PPTX.
Slides : Couverture, Palette de couleurs, Typographie, Iconographie,
         Flyer A5, Carte de visite, Slide de présentation, Réseaux sociaux.

Usage : python generate_brand_kit.py
Sortie : landing_page/VisIA_Brand_Kit.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ── Brand tokens (from tokens.css) ──────────────────────────────────────
VIOLET = RGBColor(0xB4, 0x64, 0xFF)
CYAN = RGBColor(0x00, 0xD4, 0xFF)
ROSE = RGBColor(0xFF, 0x6E, 0xB4)
DARK = RGBColor(0x1A, 0x1A, 0x2E)
DARK2 = RGBColor(0x55, 0x55, 0x70)
LIGHT = RGBColor(0xF8, 0xF7, 0xFC)
LIGHT_ALT = RGBColor(0xF0, 0xEE, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUCCESS = RGBColor(0x30, 0xD1, 0x58)
WARNING = RGBColor(0xFF, 0xD6, 0x0A)
ERROR = RGBColor(0xFF, 0x45, 0x3A)
TERTIARY = RGBColor(0x88, 0x88, 0xA0)

FONT = 'DM Sans'
SLIDE_W = Inches(13.333)  # 16:9
SLIDE_H = Inches(7.5)

OUTPUT = os.path.join(os.path.dirname(__file__), 'VisIA_Brand_Kit.pptx')


def hex_label(r, g, b):
    return f'#{r:02X}{g:02X}{b:02X}'


def add_rect(slide, left, top, width, height, fill_rgb, border_rgb=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if border_rgb:
        shape.line.color.rgb = border_rgb
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_rounded_rect(slide, left, top, width, height, fill_rgb, border_rgb=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if border_rgb:
        shape.line.color.rgb = border_rgb
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_text(slide, left, top, width, height, text, font_size=18, color=DARK,
             bold=False, align=PP_ALIGN.LEFT, font_name=FONT, anchor=MSO_ANCHOR.TOP):
    txbox = slide.shapes.add_textbox(left, top, width, height)
    txbox.text_frame.word_wrap = True
    tf = txbox.text_frame
    tf.paragraphs[0].text = text
    tf.paragraphs[0].font.size = Pt(font_size)
    tf.paragraphs[0].font.color.rgb = color
    tf.paragraphs[0].font.bold = bold
    tf.paragraphs[0].font.name = font_name
    tf.paragraphs[0].alignment = align
    tf.vertical_anchor = anchor
    return txbox


def add_multiline(slide, left, top, width, height, lines, font_size=14,
                  color=DARK, bold=False, align=PP_ALIGN.LEFT, line_spacing=1.5):
    """lines = list of (text, font_size, color, bold) or str"""
    txbox = slide.shapes.add_textbox(left, top, width, height)
    tf = txbox.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        if isinstance(line, str):
            txt, fs, c, b = line, font_size, color, bold
        else:
            txt, fs, c, b = line
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = txt
        p.font.size = Pt(fs)
        p.font.color.rgb = c
        p.font.bold = b
        p.font.name = FONT
        p.alignment = align
        p.space_after = Pt(fs * (line_spacing - 1))
    return txbox


def add_circle(slide, left, top, size, fill_rgb):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    shape.line.fill.background()
    return shape


# ════════════════════════════════════════════════════════════════
#  SLIDE BUILDERS
# ════════════════════════════════════════════════════════════════

def slide_cover(prs):
    """Slide 1 — Couverture Brand Kit"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    # Fond dark
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, DARK)
    # Bande décorative violet
    add_rect(slide, 0, Inches(5.8), SLIDE_W, Inches(0.06), VIOLET)
    # Bande cyan
    add_rect(slide, 0, Inches(5.9), SLIDE_W, Inches(0.04), CYAN)

    # Cercle décoratif
    add_circle(slide, Inches(9.5), Inches(0.8), Inches(4), VIOLET)
    # Overlay pour effet glass
    shape = add_circle(slide, Inches(9.7), Inches(1.0), Inches(3.6), DARK)
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK

    # Logo text
    add_text(slide, Inches(1), Inches(1.5), Inches(6), Inches(1.2),
             'VisIA', 72, WHITE, bold=True)
    # Subtitle
    add_text(slide, Inches(1), Inches(2.8), Inches(7), Inches(0.6),
             'Brand Kit', 36, VIOLET, bold=False)
    # Description
    add_multiline(slide, Inches(1), Inches(3.8), Inches(7), Inches(1.5), [
        ('Assistant visuel intelligent', 20, LIGHT, False),
        ('pour personnes malvoyantes', 20, LIGHT, False),
        ('', 10, LIGHT, False),
        ('Guide d\'identité visuelle — Couleurs, typographie,', 14, TERTIARY, False),
        ('flyers, cartes de visite, templates de présentation.', 14, TERTIARY, False),
    ])
    # Date
    add_text(slide, Inches(1), Inches(6.2), Inches(4), Inches(0.5),
             'Mars 2026', 14, TERTIARY)


def slide_mission(prs):
    """Slide 2 — Mission & Positionnement"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT)

    # Header bar
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'MISSION & POSITIONNEMENT', 12, TERTIARY, bold=True)

    # Mission statement
    add_multiline(slide, Inches(0.8), Inches(1.2), Inches(7), Inches(2), [
        ('Le monde visuel doit', 44, DARK, True),
        ('être accessible à tous.', 44, VIOLET, True),
    ])

    add_multiline(slide, Inches(0.8), Inches(3.5), Inches(6), Inches(2), [
        ('VisIA est une application smartphone qui aide les personnes', 16, DARK2, False),
        ('malvoyantes à percevoir, comprendre et interagir avec leur', 16, DARK2, False),
        ('environnement. Compatible avec les lunettes connectées.', 16, DARK2, False),
    ])

    # Valeurs clés (colonne droite)
    values = [
        ('Accessible', 'Interaction 100% vocale, zéro écran nécessaire'),
        ('Intelligent', 'IA en temps réel, +40 actions possibles'),
        ('Privé', 'Images non conservées, mode confidentialité'),
        ('Bilingue', 'Français et anglais, changement instantané'),
    ]
    y = Inches(1.2)
    for title, desc in values:
        add_rounded_rect(slide, Inches(8.5), y, Inches(4), Inches(1.1), WHITE, VIOLET)
        add_text(slide, Inches(8.8), y + Inches(0.15), Inches(3.5), Inches(0.4),
                 title, 16, VIOLET, bold=True)
        add_text(slide, Inches(8.8), y + Inches(0.5), Inches(3.5), Inches(0.5),
                 desc, 12, DARK2)
        y += Inches(1.3)


def slide_colors(prs):
    """Slide 3 — Palette de couleurs"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'PALETTE DE COULEURS', 12, TERTIARY, bold=True)
    add_text(slide, Inches(0.8), Inches(1.0), Inches(10), Inches(0.7),
             'Couleurs principales', 32, DARK, bold=True)

    # Primary colors
    colors_primary = [
        (VIOLET, 'Violet Principal', '#B464FF', 'Accents, CTA, gradient'),
        (CYAN, 'Cyan Secondaire', '#00D4FF', 'Gradient, highlights'),
        (ROSE, 'Rose Accent', '#FF6EB4', 'Alertes, emphase'),
        (DARK, 'Dark', '#1A1A2E', 'Texte, fonds sombres'),
    ]

    x = Inches(0.8)
    for rgb, name, hexa, usage in colors_primary:
        # Swatch
        add_rounded_rect(slide, x, Inches(2.0), Inches(2.6), Inches(1.8), rgb)
        add_text(slide, x, Inches(3.9), Inches(2.6), Inches(0.4),
                 name, 14, DARK, bold=True)
        add_text(slide, x, Inches(4.3), Inches(2.6), Inches(0.3),
                 hexa, 13, DARK2)
        add_text(slide, x, Inches(4.6), Inches(2.6), Inches(0.3),
                 usage, 11, TERTIARY)
        x += Inches(2.9)

    # Secondary / Neutral colors
    add_text(slide, Inches(0.8), Inches(5.2), Inches(10), Inches(0.5),
             'Couleurs neutres & sémantiques', 20, DARK, bold=True)

    colors_secondary = [
        (LIGHT, '#F8F7FC', 'Page BG'),
        (LIGHT_ALT, '#F0EEF8', 'Section alt'),
        (WHITE, '#FFFFFF', 'Cards'),
        (DARK2, '#555570', 'Texte sec.'),
        (TERTIARY, '#8888A0', 'Texte tert.'),
        (SUCCESS, '#30D158', 'Succès'),
        (WARNING, '#FFD60A', 'Warning'),
        (ERROR, '#FF453A', 'Erreur'),
    ]

    x = Inches(0.8)
    for rgb, hexa, label in colors_secondary:
        border = DARK2 if rgb in (WHITE, LIGHT, LIGHT_ALT) else None
        add_rounded_rect(slide, x, Inches(5.8), Inches(1.2), Inches(0.8), rgb, border)
        add_text(slide, x, Inches(6.7), Inches(1.4), Inches(0.25),
                 hexa, 9, DARK2)
        add_text(slide, x, Inches(6.9), Inches(1.4), Inches(0.25),
                 label, 9, TERTIARY)
        x += Inches(1.45)


def slide_typography(prs):
    """Slide 4 — Typographie"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TYPOGRAPHIE', 12, TERTIARY, bold=True)
    add_text(slide, Inches(0.8), Inches(1.0), Inches(10), Inches(0.7),
             'DM Sans', 36, DARK, bold=True)
    add_text(slide, Inches(0.8), Inches(1.7), Inches(10), Inches(0.5),
             'Police principale — Google Fonts, licence Open Font License', 14, DARK2)

    # Échelle typographique
    sizes = [
        ('Titre Hero', 56, True, 'fs-4xl · 56px · Bold'),
        ('Titre Section', 36, True, 'fs-2xl · 36px · Bold'),
        ('Sous-titre', 20, False, 'fs-lg · 20px · Regular'),
        ('Corps de texte', 16, False, 'fs-base · 16px · Regular'),
        ('Petit texte', 14, False, 'fs-sm · 14px · Regular'),
        ('Caption', 12, False, 'fs-xs · 12px · Medium'),
    ]

    y = Inches(2.5)
    for text, size, bold, spec in sizes:
        # Clamp to reasonable display size
        display_size = min(size, 40)
        add_text(slide, Inches(0.8), y, Inches(6), Inches(0.7),
                 text, display_size, DARK, bold=bold)
        add_text(slide, Inches(7.5), y + Inches(0.1), Inches(5), Inches(0.5),
                 spec, 12, TERTIARY)
        y += Inches(0.75)

    # Weights
    add_text(slide, Inches(0.8), Inches(5.5), Inches(5), Inches(0.5),
             'Graisses disponibles', 20, DARK, bold=True)

    weights = [
        ('Light', 300, False),
        ('Regular', 400, False),
        ('Medium', 500, False),
        ('SemiBold', 600, True),
        ('Bold', 700, True),
    ]
    x = Inches(0.8)
    for name, weight, bold in weights:
        add_rounded_rect(slide, x, Inches(6.1), Inches(2.0), Inches(1.0), WHITE, VIOLET)
        add_text(slide, x + Inches(0.2), Inches(6.2), Inches(1.6), Inches(0.5),
                 name, 18, DARK, bold=bold)
        add_text(slide, x + Inches(0.2), Inches(6.6), Inches(1.6), Inches(0.3),
                 str(weight), 12, TERTIARY)
        x += Inches(2.3)


def slide_gradient_glass(prs):
    """Slide 5 — Gradient & Glass style"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'GRADIENT & STYLE GLASS', 12, TERTIARY, bold=True)
    add_text(slide, Inches(0.8), Inches(1.0), Inches(10), Inches(0.7),
             'Identité visuelle signature', 32, DARK, bold=True)

    # Gradient principal
    add_text(slide, Inches(0.8), Inches(2.0), Inches(5), Inches(0.4),
             'Gradient principal — 135°', 16, DARK, bold=True)
    # Simuler le gradient avec des bandes
    steps = 20
    w = Inches(5)
    step_w = int(w / steps)
    for i in range(steps):
        t = i / (steps - 1)
        r = int(0xB4 + (0x00 - 0xB4) * t)
        g = int(0x64 + (0xD4 - 0x64) * t)
        b = int(0xFF + (0xFF - 0xFF) * t)
        r = max(0, min(255, r))
        g = max(0, min(255, g))
        b = max(0, min(255, b))
        add_rect(slide, Inches(0.8) + step_w * i, Inches(2.5),
                 step_w + Emu(1000), Inches(1.0), RGBColor(r, g, b))

    add_multiline(slide, Inches(0.8), Inches(3.7), Inches(5), Inches(1), [
        ('linear-gradient(135deg, #B464FF, #00D4FF)', 11, DARK2, False),
        ('Utilisé pour : boutons CTA, titres accent,', 11, TERTIARY, False),
        ('icônes, éléments décoratifs.', 11, TERTIARY, False),
    ])

    # Glass morphism
    add_text(slide, Inches(7), Inches(2.0), Inches(5), Inches(0.4),
             'Glass Morphism', 16, DARK, bold=True)

    # Glass card example
    glass = add_rounded_rect(slide, Inches(7), Inches(2.5), Inches(5.5), Inches(2.5),
                             WHITE, VIOLET)
    # Content inside glass card
    add_circle(slide, Inches(7.4), Inches(2.9), Inches(0.7), LIGHT_ALT)
    add_text(slide, Inches(8.3), Inches(2.9), Inches(3.5), Inches(0.4),
             'Carte Glass', 16, DARK, bold=True)
    add_multiline(slide, Inches(8.3), Inches(3.3), Inches(3.8), Inches(1.2), [
        ('background: rgba(255,255,255, 0.65)', 10, DARK2, False),
        ('backdrop-filter: blur(20px)', 10, DARK2, False),
        ('border: 1px solid rgba(180,100,255, 0.15)', 10, DARK2, False),
        ('border-radius: 16px', 10, DARK2, False),
        ('box-shadow: 0 8px 32px rgba(180,100,255, 0.08)', 10, DARK2, False),
    ])

    # Do & Don't
    add_text(slide, Inches(0.8), Inches(5.2), Inches(5), Inches(0.4),
             'Bonnes pratiques', 20, DARK, bold=True)

    dos = [
        'Utiliser le gradient pour les éléments interactifs (CTA)',
        'Glass cards sur fonds clairs ou fonds avec texture',
        'Cercles décoratifs violet/cyan en arrière-plan',
        'Coins arrondis (16px cards, full pour boutons)',
    ]
    donts = [
        'Gradient sur du texte body (réservé aux titres)',
        'Glass sur fond uni blanc (pas d\'effet)',
        'Mélanger plus de 2 couleurs accent simultanément',
        'Ombres portées lourdes (rester subtil)',
    ]

    y = Inches(5.7)
    add_text(slide, Inches(0.8), y, Inches(2), Inches(0.3), '✓ DO', 14, SUCCESS, bold=True)
    for do in dos:
        y += Inches(0.3)
        add_text(slide, Inches(1.1), y, Inches(5), Inches(0.3), do, 11, DARK2)

    y = Inches(5.7)
    add_text(slide, Inches(7), y, Inches(2), Inches(0.3), '✗ DON\'T', 14, ERROR, bold=True)
    for dont in donts:
        y += Inches(0.3)
        add_text(slide, Inches(7.3), y, Inches(5), Inches(0.3), dont, 11, DARK2)


def slide_flyer(prs):
    """Slide 6 — Template Flyer A5"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_ALT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TEMPLATE — FLYER A5', 12, TERTIARY, bold=True)

    # ── Flyer recto (dark) ──
    fx, fy = Inches(0.8), Inches(1.3)
    fw, fh = Inches(5.0), Inches(5.8)
    add_rounded_rect(slide, fx, fy, fw, fh, DARK)

    # Accent bar top
    add_rect(slide, fx, fy, fw, Inches(0.05), VIOLET)

    # Decorative circles
    add_circle(slide, fx + Inches(3.0), fy + Inches(0.3), Inches(2.5), VIOLET)
    # Overlay
    overlay = add_circle(slide, fx + Inches(3.15), fy + Inches(0.45), Inches(2.2), DARK)

    # Logo
    add_text(slide, fx + Inches(0.4), fy + Inches(0.5), Inches(3), Inches(0.8),
             'VisIA', 42, WHITE, bold=True)

    # Tagline
    add_multiline(slide, fx + Inches(0.4), fy + Inches(1.5), Inches(4), Inches(1.5), [
        ('Votre assistant', 28, WHITE, True),
        ('visuel intelligent', 28, VIOLET, True),
    ])

    # Description
    add_multiline(slide, fx + Inches(0.4), fy + Inches(3.0), Inches(3.8), Inches(1.5), [
        ('Application smartphone pour', 13, LIGHT, False),
        ('personnes malvoyantes.', 13, LIGHT, False),
        ('Compatible lunettes connectées.', 13, LIGHT, False),
    ])

    # Features mini list
    features = ['Vision en temps réel', 'Lecture de texte', '100% vocal', 'Bilingue FR/EN']
    y = fy + Inches(4.0)
    for feat in features:
        add_text(slide, fx + Inches(0.4), y, Inches(4), Inches(0.3),
                 f'→  {feat}', 11, CYAN)
        y += Inches(0.3)

    # Contact
    add_text(slide, fx + Inches(0.4), fy + Inches(5.3), Inches(4), Inches(0.3),
             'contact@visia.fr', 11, TERTIARY)

    # ── Flyer verso (light) ──
    vx = Inches(6.8)
    add_rounded_rect(slide, vx, fy, fw, fh, WHITE, VIOLET)

    add_text(slide, vx + Inches(0.4), fy + Inches(0.4), Inches(4), Inches(0.5),
             'Comment ça marche ?', 22, DARK, bold=True)

    steps = [
        ('1', 'Installez l\'app', 'Téléchargez VisIA sur votre smartphone iOS ou Android.'),
        ('2', 'Connectez vos lunettes', 'Associez vos Ray-Ban Meta ou smart glasses en Bluetooth.'),
        ('3', 'Parlez à VisIA', 'Demandez ce que vous voulez savoir. VisIA analyse et répond.'),
    ]
    y = fy + Inches(1.2)
    for num, title, desc in steps:
        add_circle(slide, vx + Inches(0.4), y, Inches(0.5), VIOLET)
        add_text(slide, vx + Inches(0.4), y + Inches(0.05), Inches(0.5), Inches(0.45),
                 num, 18, WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, vx + Inches(1.1), y + Inches(0.0), Inches(3.5), Inches(0.35),
                 title, 14, DARK, bold=True)
        add_text(slide, vx + Inches(1.1), y + Inches(0.35), Inches(3.5), Inches(0.5),
                 desc, 11, DARK2)
        y += Inches(1.1)

    # Features grid
    add_text(slide, vx + Inches(0.4), fy + Inches(4.0), Inches(4), Inches(0.4),
             'Fonctionnalités clés', 16, DARK, bold=True)

    feature_items = [
        'Scène & objets', 'Lecture OCR', 'Visages', 'QR codes',
        'Recherche vocale', 'Web & GPS', 'Mains libres', 'FR / EN',
    ]
    x_off = vx + Inches(0.4)
    y_off = fy + Inches(4.5)
    for i, feat in enumerate(feature_items):
        col = i % 2
        row = i // 2
        px = x_off + Inches(col * 2.2)
        py = y_off + Inches(row * 0.32)
        add_text(slide, px, py, Inches(2.2), Inches(0.3),
                 f'•  {feat}', 10, DARK2)


def slide_business_card(prs):
    """Slide 7 — Carte de visite"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_ALT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TEMPLATE — CARTE DE VISITE', 12, TERTIARY, bold=True)

    # ── Recto (dark) ──
    cx, cy = Inches(0.8), Inches(1.5)
    cw, ch = Inches(5.5), Inches(3.2)
    add_rounded_rect(slide, cx, cy, cw, ch, DARK)

    # Thin accent line
    add_rect(slide, cx, cy, cw, Inches(0.04), VIOLET)

    # Decorative circle
    add_circle(slide, cx + Inches(3.8), cy + Inches(1.5), Inches(2.5), VIOLET)
    add_circle(slide, cx + Inches(3.95), cy + Inches(1.65), Inches(2.2), DARK)

    # Logo
    add_text(slide, cx + Inches(0.5), cy + Inches(0.5), Inches(3), Inches(0.6),
             'VisIA', 36, WHITE, bold=True)
    add_text(slide, cx + Inches(0.5), cy + Inches(1.1), Inches(3.5), Inches(0.4),
             'Assistant visuel intelligent', 12, TERTIARY)

    # Nom
    add_text(slide, cx + Inches(0.5), cy + Inches(1.8), Inches(3), Inches(0.4),
             'Prénom Nom', 18, WHITE, bold=True)
    add_text(slide, cx + Inches(0.5), cy + Inches(2.2), Inches(3), Inches(0.3),
             'Titre / Fonction', 12, VIOLET)
    add_text(slide, cx + Inches(0.5), cy + Inches(2.6), Inches(3), Inches(0.3),
             'contact@visia.fr', 11, LIGHT)

    # ── Verso (light) ──
    vx = Inches(7.0)
    add_rounded_rect(slide, vx, cy, cw, ch, WHITE, VIOLET)

    # Logo centered
    add_text(slide, vx, cy + Inches(0.8), cw, Inches(0.6),
             'VisIA', 32, DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, vx, cy + Inches(1.4), cw, Inches(0.4),
             'Assistant visuel intelligent', 12, DARK2, align=PP_ALIGN.CENTER)
    add_text(slide, vx, cy + Inches(1.8), cw, Inches(0.4),
             'pour personnes malvoyantes', 12, DARK2, align=PP_ALIGN.CENTER)

    # Contact info centered
    add_text(slide, vx, cy + Inches(2.4), cw, Inches(0.3),
             'contact@visia.fr  ·  visia.fr', 11, TERTIARY, align=PP_ALIGN.CENTER)

    # Instructions
    add_text(slide, Inches(0.8), Inches(5.2), Inches(11), Inches(0.4),
             'Format : 85 × 55 mm  ·  Impression recto-verso  ·  Papier couché mat 350g recommandé', 12, TERTIARY)

    # Variantes de couleur
    add_text(slide, Inches(0.8), Inches(5.8), Inches(5), Inches(0.4),
             'Variantes', 16, DARK, bold=True)

    variants = [
        ('Dark / Violet', DARK, VIOLET),
        ('Light / Violet', WHITE, VIOLET),
        ('Violet / White', VIOLET, WHITE),
    ]
    x = Inches(0.8)
    for name, bg, accent in variants:
        add_rounded_rect(slide, x, Inches(6.3), Inches(2.8), Inches(0.8), bg, accent)
        txt_color = WHITE if bg == DARK or bg == VIOLET else DARK
        add_text(slide, x + Inches(0.2), Inches(6.4), Inches(2.4), Inches(0.6),
                 name, 12, txt_color, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        x += Inches(3.2)


def slide_presentation_template(prs):
    """Slide 8 — Template slide de présentation"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_ALT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TEMPLATE — SLIDE DE PRÉSENTATION', 12, TERTIARY, bold=True)

    # Mini slide preview - Title slide
    sx, sy = Inches(0.6), Inches(1.3)
    sw, sh = Inches(5.8), Inches(2.7)
    add_rounded_rect(slide, sx, sy, sw, sh, DARK)
    add_rect(slide, sx, sy, sw, Inches(0.03), VIOLET)
    add_circle(slide, sx + Inches(3.8), sy + Inches(0.2), Inches(2.2), VIOLET)
    add_circle(slide, sx + Inches(3.9), sy + Inches(0.3), Inches(2.0), DARK)
    add_text(slide, sx + Inches(0.3), sy + Inches(0.4), Inches(3), Inches(0.4),
             'VisIA', 24, WHITE, bold=True)
    add_text(slide, sx + Inches(0.3), sy + Inches(0.9), Inches(4), Inches(0.4),
             'Titre de la présentation', 16, VIOLET, bold=True)
    add_text(slide, sx + Inches(0.3), sy + Inches(1.4), Inches(4), Inches(0.3),
             'Sous-titre · Date · Auteur', 10, TERTIARY)

    # Mini slide preview - Content slide
    sx2 = Inches(7.0)
    add_rounded_rect(slide, sx2, sy, sw, sh, WHITE, VIOLET)
    add_rect(slide, sx2, sy, sw, Inches(0.03), VIOLET)
    add_text(slide, sx2 + Inches(0.3), sy + Inches(0.2), Inches(5), Inches(0.3),
             'Titre de section', 18, DARK, bold=True)
    add_rect(slide, sx2 + Inches(0.3), sy + Inches(0.6), Inches(1.5), Inches(0.03), VIOLET)
    for i in range(4):
        add_text(slide, sx2 + Inches(0.3), sy + Inches(0.8 + i * 0.35), Inches(5), Inches(0.3),
                 f'•  Point clé numéro {i+1}', 10, DARK2)
    add_text(slide, sx2 + Inches(0.3), sy + Inches(2.35), Inches(3), Inches(0.2),
             'VisIA — visia.fr', 8, TERTIARY)

    # Layout guidelines
    add_text(slide, Inches(0.8), Inches(4.3), Inches(10), Inches(0.4),
             'Règles de mise en page', 20, DARK, bold=True)

    rules = [
        ('Marges', '24px minimum sur tous les bords'),
        ('Titre', 'DM Sans Bold 36px, couleur Dark (#1A1A2E)'),
        ('Sous-titre', 'DM Sans Regular 20px, couleur Violet (#B464FF)'),
        ('Corps', 'DM Sans Regular 16px, couleur Secondary (#555570)'),
        ('Accents', 'Trait violet sous les titres, cercles décoratifs en arrière-plan'),
        ('Fond', 'Light (#F8F7FC) ou Dark (#1A1A2E) — pas de blanc pur'),
        ('Footer', 'Logo VisIA + URL en bas à gauche, taille 8-10px'),
    ]

    y = Inches(4.8)
    for label, value in rules:
        add_text(slide, Inches(0.8), y, Inches(2), Inches(0.3),
                 label, 12, VIOLET, bold=True)
        add_text(slide, Inches(3.0), y, Inches(9), Inches(0.3),
                 value, 12, DARK2)
        y += Inches(0.32)


def slide_social_media(prs):
    """Slide 9 — Templates réseaux sociaux"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_ALT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TEMPLATES — RÉSEAUX SOCIAUX', 12, TERTIARY, bold=True)

    # Post carré (Instagram)
    add_text(slide, Inches(0.8), Inches(1.1), Inches(3), Inches(0.3),
             'Post Instagram (1080×1080)', 12, DARK2)
    sq = Inches(3.0)
    add_rounded_rect(slide, Inches(0.8), Inches(1.5), sq, sq, DARK)
    add_rect(slide, Inches(0.8), Inches(1.5), sq, Inches(0.03), VIOLET)
    add_circle(slide, Inches(2.2), Inches(2.0), Inches(1.8), VIOLET)
    add_circle(slide, Inches(2.3), Inches(2.1), Inches(1.6), DARK)
    add_text(slide, Inches(1.1), Inches(2.0), Inches(2.5), Inches(0.4),
             'VisIA', 28, WHITE, bold=True)
    add_multiline(slide, Inches(1.1), Inches(2.5), Inches(2.5), Inches(1), [
        ('Votre assistant', 14, WHITE, False),
        ('visuel intelligent', 14, VIOLET, True),
    ])
    add_text(slide, Inches(1.1), Inches(3.8), Inches(2.5), Inches(0.3),
             'visia.fr', 10, TERTIARY)

    # Bannière LinkedIn (1584×396)
    add_text(slide, Inches(0.8), Inches(4.8), Inches(5), Inches(0.3),
             'Bannière LinkedIn (1584×396)', 12, DARK2)
    bw, bh = Inches(11.5), Inches(2.0)
    add_rounded_rect(slide, Inches(0.8), Inches(5.2), bw, bh, DARK)
    add_rect(slide, Inches(0.8), Inches(5.2), bw, Inches(0.03), VIOLET)
    add_circle(slide, Inches(9.0), Inches(4.9), Inches(2.8), VIOLET)
    add_circle(slide, Inches(9.15), Inches(5.05), Inches(2.5), DARK)
    add_text(slide, Inches(1.3), Inches(5.5), Inches(4), Inches(0.5),
             'VisIA', 32, WHITE, bold=True)
    add_text(slide, Inches(1.3), Inches(6.0), Inches(6), Inches(0.4),
             'Assistant visuel intelligent pour personnes malvoyantes', 14, LIGHT)
    add_text(slide, Inches(1.3), Inches(6.5), Inches(4), Inches(0.3),
             'visia.fr', 11, CYAN)

    # Story format
    add_text(slide, Inches(4.4), Inches(1.1), Inches(3), Inches(0.3),
             'Story (1080×1920)', 12, DARK2)
    stw, sth = Inches(1.7), Inches(3.0)
    add_rounded_rect(slide, Inches(4.4), Inches(1.5), stw, sth, DARK)
    add_rect(slide, Inches(4.4), Inches(1.5), stw, Inches(0.02), VIOLET)
    add_text(slide, Inches(4.5), Inches(2.2), Inches(1.5), Inches(0.3),
             'VisIA', 16, WHITE, bold=True)
    add_text(slide, Inches(4.5), Inches(2.6), Inches(1.5), Inches(0.5),
             'Décrivez le monde', 9, VIOLET, bold=True)
    add_text(slide, Inches(4.5), Inches(3.9), Inches(1.5), Inches(0.3),
             'visia.fr', 7, TERTIARY)

    # OG Image
    add_text(slide, Inches(6.5), Inches(1.1), Inches(5), Inches(0.3),
             'OG Image (1200×630)', 12, DARK2)
    ow, oh = Inches(5.5), Inches(2.9)
    add_rounded_rect(slide, Inches(6.5), Inches(1.5), ow, oh, DARK)
    add_rect(slide, Inches(6.5), Inches(1.5), ow, Inches(0.03), VIOLET)
    add_circle(slide, Inches(9.5), Inches(1.5), Inches(2.5), VIOLET)
    add_circle(slide, Inches(9.6), Inches(1.6), Inches(2.3), DARK)
    add_text(slide, Inches(6.9), Inches(2.0), Inches(4), Inches(0.4),
             'VisIA', 24, WHITE, bold=True)
    add_text(slide, Inches(6.9), Inches(2.5), Inches(4), Inches(0.6),
             'Assistant visuel intelligent\npour personnes malvoyantes', 11, LIGHT)
    add_text(slide, Inches(6.9), Inches(3.6), Inches(4), Inches(0.3),
             'visia.fr', 10, CYAN)


def slide_usage_rules(prs):
    """Slide 10 — Règles d'utilisation du logo"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'UTILISATION DU LOGO & MARQUE', 12, TERTIARY, bold=True)
    add_text(slide, Inches(0.8), Inches(1.0), Inches(10), Inches(0.7),
             'Règles d\'utilisation', 32, DARK, bold=True)

    # Logo variants
    add_text(slide, Inches(0.8), Inches(2.0), Inches(5), Inches(0.4),
             'Variantes du logo', 18, DARK, bold=True)

    # Dark bg
    add_rounded_rect(slide, Inches(0.8), Inches(2.5), Inches(3), Inches(1.5), DARK)
    add_text(slide, Inches(0.8), Inches(2.8), Inches(3), Inches(0.6),
             'VisIA', 32, WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(0.8), Inches(3.5), Inches(3), Inches(0.3),
             'Sur fond sombre', 10, TERTIARY, align=PP_ALIGN.CENTER)

    # Light bg
    add_rounded_rect(slide, Inches(4.2), Inches(2.5), Inches(3), Inches(1.5), WHITE, DARK2)
    add_text(slide, Inches(4.2), Inches(2.8), Inches(3), Inches(0.6),
             'VisIA', 32, DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(4.2), Inches(3.5), Inches(3), Inches(0.3),
             'Sur fond clair', 10, DARK2, align=PP_ALIGN.CENTER)

    # Violet bg
    add_rounded_rect(slide, Inches(7.6), Inches(2.5), Inches(3), Inches(1.5), VIOLET)
    add_text(slide, Inches(7.6), Inches(2.8), Inches(3), Inches(0.6),
             'VisIA', 32, WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(slide, Inches(7.6), Inches(3.5), Inches(3), Inches(0.3),
             'Sur fond violet', 10, WHITE, align=PP_ALIGN.CENTER)

    # Spacing rules
    add_text(slide, Inches(0.8), Inches(4.5), Inches(5), Inches(0.4),
             'Zone de protection', 18, DARK, bold=True)
    add_multiline(slide, Inches(0.8), Inches(5.0), Inches(5), Inches(1), [
        ('Maintenir un espace libre autour du logo', 12, DARK2, False),
        ('égal à la hauteur du « V » de VisIA.', 12, DARK2, False),
        ('Ne jamais placer d\'éléments dans cette zone.', 12, DARK2, False),
    ])

    # Naming
    add_text(slide, Inches(7), Inches(4.5), Inches(5), Inches(0.4),
             'Écriture de la marque', 18, DARK, bold=True)

    naming_do = [
        ('VisIA', '← Toujours avec V et IA en majuscules', SUCCESS),
        ('', '', WHITE),
    ]
    naming_dont = [
        ('Visia', '← Jamais en casse titre', ERROR),
        ('visia', '← Jamais en minuscules', ERROR),
        ('VISIA', '← Jamais en full caps', ERROR),
        ('Vis-IA', '← Jamais avec tiret', ERROR),
    ]

    y = Inches(5.0)
    for text, note, color in naming_do:
        if text:
            add_text(slide, Inches(7), y, Inches(1.2), Inches(0.3),
                     text, 14, DARK, bold=True)
            add_text(slide, Inches(8.5), y, Inches(3.5), Inches(0.3),
                     note, 11, color)
            y += Inches(0.35)
    for text, note, color in naming_dont:
        add_text(slide, Inches(7), y, Inches(1.2), Inches(0.3),
                 text, 14, DARK2)
        add_text(slide, Inches(8.5), y, Inches(3.5), Inches(0.3),
                 note, 11, color)
        y += Inches(0.35)


def slide_poster_a3(prs):
    """Slide 11 — Template Poster / Affiche A3"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_ALT)
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), VIOLET)

    add_text(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.5),
             'TEMPLATE — POSTER / AFFICHE', 12, TERTIARY, bold=True)

    # Poster preview
    px, py = Inches(3.0), Inches(1.2)
    pw, ph = Inches(7.0), Inches(5.8)
    add_rounded_rect(slide, px, py, pw, ph, DARK)
    add_rect(slide, px, py, pw, Inches(0.04), VIOLET)

    # Big decorative circle
    add_circle(slide, px + Inches(4.0), py - Inches(0.5), Inches(4.5), VIOLET)
    add_circle(slide, px + Inches(4.2), py - Inches(0.3), Inches(4.1), DARK)

    # Title
    add_text(slide, px + Inches(0.5), py + Inches(0.5), Inches(5), Inches(0.6),
             'VisIA', 48, WHITE, bold=True)

    add_multiline(slide, px + Inches(0.5), py + Inches(1.3), Inches(5), Inches(1.5), [
        ('Votre assistant visuel', 28, WHITE, True),
        ('intelligent, en temps réel.', 28, VIOLET, True),
    ])

    add_multiline(slide, px + Inches(0.5), py + Inches(2.8), Inches(4.5), Inches(1), [
        ('Application smartphone pour personnes malvoyantes.', 14, LIGHT, False),
        ('Compatible lunettes connectées Ray-Ban Meta.', 14, LIGHT, False),
        ('', 8, LIGHT, False),
        ('40+ actions  ·  <2s réponse  ·  100% vocal  ·  FR/EN', 12, CYAN, False),
    ])

    # CTA
    cta = add_rounded_rect(slide, px + Inches(0.5), py + Inches(4.3), Inches(2.5), Inches(0.6), VIOLET)
    add_text(slide, px + Inches(0.5), py + Inches(4.35), Inches(2.5), Inches(0.55),
             'Demander une démo', 13, WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_text(slide, px + Inches(0.5), py + Inches(5.1), Inches(4), Inches(0.3),
             'contact@visia.fr  ·  visia.fr', 11, TERTIARY)


# ════════════════════════════════════════════════════════════════
#  MAIN
# ════════════════════════════════════════════════════════════════

def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_cover(prs)
    slide_mission(prs)
    slide_colors(prs)
    slide_typography(prs)
    slide_gradient_glass(prs)
    slide_flyer(prs)
    slide_business_card(prs)
    slide_presentation_template(prs)
    slide_social_media(prs)
    slide_usage_rules(prs)
    slide_poster_a3(prs)

    prs.save(OUTPUT)
    print(f'Brand Kit généré : {OUTPUT}')
    print(f'  → {len(prs.slides)} slides')


if __name__ == '__main__':
    main()
