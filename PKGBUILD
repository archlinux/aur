# Maintainer: tuanlyphong
pkgname=anime_tui
pkgver=r61.g37abfd9
pkgrel=1
pkgdesc='Terminal anime browser and player'
arch=('any')
url='https://github.com/tuanlyphong/anime_tui'
license=('custom:project')
depends=('nodejs>=20.19.0' 'fzf' 'mpv' 'java-runtime>=21')
optdepends=('chromium: browser fallback for episode and stream discovery'
            'pyside6>=6.8: DU playback and automatic fallback (requires qt6-webengine)'
            'qt6-webengine>=6.8: DU playback and automatic fallback (requires pyside6)'
            'chafa: display poster previews'
            'curl: download posters for chafa')
makedepends=('git' 'npm')
source=("git+${url}.git#commit=37abfd9e93cde0bdd1cbf7b1469f16bda1b3244c")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/anime_tui"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/anime_tui"
  npm ci --omit=dev --ignore-scripts --no-audit --no-fund
}

package() {
  cd "$srcdir/anime_tui"
  install -dm755 "$pkgdir/usr/share/anime-tui"
  cp -a anime.js lib package.json package-lock.json node_modules abyss-dl.jar \
    "$pkgdir/usr/share/anime-tui/"
  install -Dm755 tui_anime.sh "$pkgdir/usr/share/anime-tui/tui_anime.sh"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -dm755 "$pkgdir/usr/bin"
  cat >"$pkgdir/usr/bin/anime-tui" <<'EOF'
#!/bin/sh
export ABYSS_DL_JAR="${ABYSS_DL_JAR:-/usr/share/anime-tui/abyss-dl.jar}"
exec /usr/share/anime-tui/tui_anime.sh "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/anime-tui"
}
