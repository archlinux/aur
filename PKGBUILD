# Maintainer: Federico Cerruti <cerruti.federico@gmail.com>

pkgname=popcornbox
_srcname=PopcornBox
pkgver=3.2
pkgrel=1
pkgdesc='GTK4 media client for Stremio-compatible addons and Nuvio plugins, with an integrated mpv player'
arch=('any')
url='https://github.com/fastrizwaan/PopcornBox'
license=('GPL-3.0-or-later')
depends=(
  'glib2'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libtorrent-rasterbar' # Python bindings, for torrent streams
  'python'
  'python-gobject'
  'python-mpv'
)
makedepends=(
  'blueprint-compiler'
  'meson'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
optdepends=(
  'deno: run Nuvio plugins (sandboxed JavaScript scrapers)'
  'yt-dlp: play trailers'
  'yt-dlp-ejs: solve YouTube JS challenges for trailers (needs deno)'
  'python-cryptography: for custom Python plugins that need it'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('7d949a154818e87d0ca6d7fa7b42b6b538701abd5a26de76e709c1b141a16bb5')

build() {
  arch-meson "$_srcname-$pkgver" build
  meson compile -C build
}

check() {
  # desktop-file-validate, appstreamcli validate, glib-compile-schemas --dry-run
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"

  # Sources go to a root-owned datadir, so precompile them or Python
  # recompiles ~3 MB of modules on every launch.
  local _moddir=/usr/share/popcorn-box/popcornbox
  python -m compileall -q -d "$_moddir" "$pkgdir$_moddir"
  python -O -m compileall -q -d "$_moddir" "$pkgdir$_moddir"
}
