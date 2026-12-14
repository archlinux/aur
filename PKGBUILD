# Maintainer: Sora
pkgname=ttf-sarasa-gothic-weights-mod
pkgver=1.0.44
pkgrel=1
pkgdesc="Sarasa Gothic Unhinted TTC with weights shifted up (SemiBold as Regular)"
arch=('any')
url="https://github.com/be5invis/Sarasa-Gothic"
license=('OFL-1.1')
provides=('ttf-fonts' 'ttf-sarasa-gothic')
conflicts=('ttf-sarasa-gothic')
makedepends=('python-fonttools')
source=(
  "${url}/releases/download/v${pkgver}/Sarasa-TTC-Unhinted-${pkgver}.7z"
  "${url}/raw/refs/heads/main/LICENSE"
)
sha256sums=('5f0fdb81717847d90a4d47635c256988da70acf6403cf25bdfc0983200275b5b'
            '32c932e0dbae4f6e6386964bbc2d04178707665a05ca65cf636241af13d50a53')

prepare() {
  rm -rf "$srcdir/orig" "$srcdir/mod"
  mkdir -p "$srcdir/orig" "$srcdir/mod"
  mv "$srcdir/"*.ttc "$srcdir/orig"
}

build() {
  python3 - "$srcdir/orig" "$srcdir/mod" << 'EOF'
import os
import sys
import shutil
from fontTools.ttLib.ttCollection import TTCollection

SRC_DIR = sys.argv[1]
OUT_DIR = sys.argv[2]

TARGETS = {
    "ExtraLight":       (200, False, "ExtraLight", "Regular"),
    "ExtraLightItalic": (200, True,  "ExtraLight", "Italic"),
    "Light":            (300, False, "Light",      "Regular"),
    "LightItalic":      (300, True,  "Light",      "Italic"),
    "Regular":          (400, False, "",           "Regular"),
    "Italic":           (400, True,  "",           "Italic"),
}

def transform_ttc(src_file, out_file, target_key):
    weight, is_italic, weight_name, ribbi_sub = TARGETS[target_key]
    print(f"Processing: {src_file} -> {out_file} ({target_key}, weight={weight})")

    ttc = TTCollection(os.path.join(SRC_DIR, src_file), shareTables=False)

    for font in ttc.fonts:
        os2 = font["OS/2"]
        os2.usWeightClass = weight
        os2.fsSelection &= ~(0x01 | 0x20 | 0x40)
        os2.fsSelection |= (0x01 if is_italic else 0x40)

        head = font["head"]
        head.macStyle &= ~(0x01 | 0x02)
        if is_italic:
            head.macStyle |= 0x02

        name_table = font["name"]
        groups = {}
        for rec in name_table.names:
            key = (rec.platformID, rec.platEncID, rec.langID)
            groups.setdefault(key, {})[rec.nameID] = rec

        for (plat, enc, lang), recs in groups.items():
            if 16 in recs:
                base_family = recs[16].toUnicode()
            elif 1 in recs:
                base_family = recs[1].toUnicode()
                for suffix in (" ExtraLight", " Light", " SemiBold", " Bold"):
                    if base_family.endswith(suffix):
                        base_family = base_family[:-len(suffix)]
                        break
            else:
                continue

            if weight_name:
                id1 = f"{base_family} {weight_name}"
                id17 = f"{weight_name} Italic" if is_italic else weight_name
                id4 = f"{base_family} {id17}"
            else:
                id1 = base_family
                id17 = "Italic" if is_italic else "Regular"
                id4 = f"{base_family} Italic" if is_italic else base_family

            name_table.setName(id1,         1,  plat, enc, lang)
            name_table.setName(ribbi_sub,   2,  plat, enc, lang)
            name_table.setName(id4,         4,  plat, enc, lang)
            name_table.setName(base_family, 16, plat, enc, lang)
            name_table.setName(id17,        17, plat, enc, lang)

            if 6 in recs:
                ps_parts = [base_family.replace(" ", "-")]
                if weight_name:
                    ps_parts.append(weight_name)
                if is_italic:
                    ps_parts.append("Italic")
                elif not weight_name:
                    ps_parts.append("Regular")
                name_table.setName("-".join(ps_parts), 6, plat, enc, lang)

    ttc.save(os.path.join(OUT_DIR, out_file), shareTables=True)

MAPPING = [
    ("Sarasa-Light.ttc",          "Sarasa-ExtraLight.ttc",       "ExtraLight"),
    ("Sarasa-LightItalic.ttc",    "Sarasa-ExtraLightItalic.ttc", "ExtraLightItalic"),
    ("Sarasa-Regular.ttc",        "Sarasa-Light.ttc",            "Light"),
    ("Sarasa-Italic.ttc",         "Sarasa-LightItalic.ttc",      "LightItalic"),
    ("Sarasa-SemiBold.ttc",       "Sarasa-Regular.ttc",          "Regular"),
    ("Sarasa-SemiBoldItalic.ttc", "Sarasa-Italic.ttc",           "Italic"),
]

for src, dst, key in MAPPING:
    transform_ttc(src, dst, key)

for bold_file in ("Sarasa-Bold.ttc", "Sarasa-BoldItalic.ttc"):
    shutil.copy2(os.path.join(SRC_DIR, bold_file), os.path.join(OUT_DIR, bold_file))
    print(f"Copied: {bold_file}")
EOF
}

package() {
  install -Dm644 "$srcdir/mod/"*.ttc -t "$pkgdir/usr/share/fonts/$pkgname/"
  install -Dm644 "$srcdir/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}

