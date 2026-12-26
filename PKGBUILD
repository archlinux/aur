# Maintainer: Robert Holak <rholak@users.noreply.github.com>
# Wallpapers for whelk-shell: at least two per theme, each with a known source.
# See CREDITS.md. Installs beside the themes, where omarchy-theme-set looks.

pkgname='whelk-backgrounds'
pkgver=1.0.0
pkgrel=1
pkgdesc='Wallpapers for the Whelk desktop themes'
arch=('any')
url='https://github.com/whelk-desktop/whelk-pkgs'
license=('MIT' 'LicenseRef-public-domain')
makedepends=('python' 'librsvg' 'imagemagick' 'libwebp')
# Shares file names with Omarchy's wallpaper package.
conflicts=('omarchy-themes-backgrounds')

_omarchy='470ba00c2fc246eaa5903863d9a81c48225687e1' # keep in step with whelk-shell
_osaka='bc18781cdd0102f86cbc3e82c6bd6d420c8025b9'
_classics='https://raw.githubusercontent.com/omacom/omarchy-themes-backgrounds/c239daa9f04777567e91598414591d4fdbd85fbf'
source=("omarchy-${_omarchy}.tar.gz::https://github.com/omacom/omarchy/archive/${_omarchy}.tar.gz"
        "osaka-jade-colors-${_osaka::8}.toml::https://raw.githubusercontent.com/omacom/omarchy-osaka-jade-theme/${_osaka}/colors.toml"
        "gruvbox--1-the-backwater.jpg::${_classics}/gruvbox/1-the-backwater.jpg"
        "gruvbox--2-rain-in-an-oak-forest.webp::${_classics}/gruvbox/2-rain-in-an-oak-forest.webp"
        "gruvbox--3-ordrup-krat.webp::${_classics}/gruvbox/3-ordrup-krat.webp"
        "gruvbox--4-february-fill-dyke.webp::${_classics}/gruvbox/4-february-fill-dyke.webp"
        "gruvbox--5-november-morning.webp::${_classics}/gruvbox/5-november-morning.webp"
        "kanagawa--1-kanagawa.jpg::${_classics}/kanagawa/1-kanagawa.jpg"
        "kanagawa--2-red-fuji.webp::${_classics}/kanagawa/2-red-fuji.webp"
        "ethereal--3-carina-nebula.webp::${_classics}/ethereal/3-carina-nebula.webp"
        "ethereal--4-orion-nebula.webp::${_classics}/ethereal/4-orion-nebula.webp"
        'draw.py' 'themes.txt' 'CREDITS.md' 'LICENSE')
sha256sums=('7fc7a8e998b1434a94e47686062b3e0825629f36247dde99ca2235fa37ebfcb2'
            '4e6b6f1c49e38dfad7a248a9a0e456f4bfb84752837bc0dcd79c7e88ae2aaa7c'
            '13cfc6ae370af984c08a820ff81b56a0febb0fbfe9712a6db128b94d14ecaac6'
            '301d4ebc6f8a1e2a5f5defe323853f3bc53f0c5de20d00b908947d5ab2c13b3e'
            '05cdb1b0f97168bf8e2ee583c7e93d2fb09b14f8f0a7a31c7f66afc9d43bd6ff'
            '89abedeb2d2dc6f4117250c49ca7b7845dd82bcc1b5af5d79a6826bad8ffb722'
            'bc2f5a50d15cef50b1db8c7f1916d173a972b41ddd2fc8dae3f8a3c10de9b973'
            '9b817d717688539f0db87603b661992839c3cbb5d4918a02a4efc05c9f88b27d'
            '2253372fcbc797dafb9d35fac86a362fb1443861eb8c0ac9678ff8d566908d42'
            'f05a1f7cdcff6ecb5f8e35e409f6236f41857344001963e25ad63f8d37f50c1a'
            '12b1de22fec0798bae995ec59664624077f83a963b6d04c2fbe43d3667c43d25'
            'cd66f8a6d734690a0c71d02912fda3e5feca2efb339364dbae682253ef319e82'
            'b947d54977a4f67d05f8a0c99504a32d92dd2863a5122f71432010f3dc529635'
            'f2fc3c270583756e7fa8d29a408be9c43b3ba428ae5d2b5427ebfe842f96063d'
            'a112b6bc3a55f9f10b64674ddefff7d63050c7071cb92d75b881f58b41ea96ed')

build() {
  local theme scene pattern colors n design svg
  mkdir -p art
  while read -r theme scene pattern; do
    [[ $theme == '#' ]] && continue
    colors="omarchy-${_omarchy}/themes/$theme/colors.toml"
    [[ $theme == osaka-jade ]] && colors="osaka-jade-colors-${_osaka::8}.toml"
    for n in 1 2; do
      # The shell caches a wallpaper by its path in the current theme, so names
      # must differ between themes or switching keeps the old picture.
      design="scene:$scene" svg="art/$theme--1-$theme-whelk.svg"
      ((n == 1)) || design=$pattern svg="art/$theme--2-$theme-$pattern.svg"
      python -I draw.py "$design" "$colors" "$svg"
      rsvg-convert -o "${svg%.svg}.png" "$svg"
      # Fine grain hides the 8-bit steps in gradients.
      local grain=()
      if grep -q 'Gradient id' "$svg"; then grain=(-seed 7 -attenuate 0.12 +noise Gaussian); fi
      magick "${svg%.svg}.png" -alpha off "${grain[@]}" -define webp:method=6 \
        -define webp:use-sharp-yuv=true -quality 92 "${svg%.svg}.webp"
    done
  done < themes.txt
}

check() {
  # Every theme whelk-shell ships needs at least two wallpapers.
  local theme count files=(art/*.webp *--*.webp *--*.jpg)
  for theme in $(ls "omarchy-${_omarchy}/themes") osaka-jade; do
    count=$(printf '%s\n' "${files[@]##*/}" | grep -c "^$theme--")
    ((count >= 2)) || { echo "$theme has $count wallpapers" >&2; return 1; }
  done
  [[ -z $(printf '%s\n' "${files[@]##*--}" | sort | uniq -d) ]]
}

package() {
  local file name
  for file in art/*.webp *--*.webp *--*.jpg; do
    name=${file##*/}
    install -Dm644 "$file" "$pkgdir/usr/share/omarchy/themes/${name%%--*}/backgrounds/${name#*--}"
  done
  install -Dm644 LICENSE CREDITS.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "omarchy-${_omarchy}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/Omarchy-LICENSE"
}
