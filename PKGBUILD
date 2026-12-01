# Maintainer: Federico Cerruti <cerruti.federico@gmail.com>

pkgname=chelsea
pkgver=0.3.0
pkgrel=1
pkgdesc='Discover and watch movies and series from your Stremio addons (libadwaita, built-in mpv player)'
arch=('any')
url='https://github.com/riyaniii/Chelsea'
license=('GPL-3.0-or-later')
depends=(
  'glib2'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libepoxy'
  'libglvnd'
  'libsecret'
  'mpv'
  'nuvio-engine>=0.1.6'
  'python'
  'python-cairo'
  'python-diskcache'
  'python-gobject'
  'python-httpx'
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
  'jellyfin-server: Stash page that organises your downloads'
  'org.freedesktop.secrets: keep Stremio sign-in between sessions'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('0cd6e8997d0ae1d9111f5b77fe33fb470c00ac282c8189bfc8608d6557d23f33')

prepare() {
  cd Chelsea-$pkgver
  # Launcher defaults, all still overridable from the environment:
  # - the GL renderer for the mpv video widget, as the Flatpak uses
  # - the system jellyfin-server (and the jellyfin-ffmpeg it depends on) for
  #   the Stash page, instead of the Flatpak's /app paths
  sed -i "/^sys.path.insert(1, pkgdatadir)/a\\
os.environ.setdefault('GSK_RENDERER', 'gl')\\
os.environ.setdefault('CHELSEA_JELLYFIN', '/usr/lib/jellyfin/jellyfin')\\
os.environ.setdefault('CHELSEA_FFMPEG', '/usr/lib/jellyfin-ffmpeg/ffmpeg')" src/chelsea.in
  grep -q CHELSEA_FFMPEG src/chelsea.in
  grep -q 'os.environ.get("CHELSEA_JELLYFIN"' src/integrations/jellyfin.py
  grep -q 'os.environ.get("CHELSEA_FFMPEG"' src/integrations/jellyfin.py
}

build() {
  # meson silently reuses an existing build dir, even one from an older pkgver
  rm -rf build
  arch-meson Chelsea-$pkgver build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
