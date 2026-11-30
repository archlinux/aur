# Maintainer: Federico Cerruti <cerruti.federico@gmail.com>

pkgname=chelsea
pkgver=0.2.0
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
sha256sums=('d1138b96b44a84ec4f7dcf774ba1ac57e7a8d3f7fb2b4e43c9c3c47b1958ffe4')

prepare() {
  cd Chelsea-$pkgver
  # Use the GL renderer for the mpv video widget, as the Flatpak does;
  # it can still be overridden from the environment.
  sed -i "/^sys.path.insert(1, pkgdatadir)/a\\
os.environ.setdefault('GSK_RENDERER', 'gl')" src/chelsea.in
  grep -q GSK_RENDERER src/chelsea.in

  # The private Jellyfin server behind the Stash page is looked up at Flatpak
  # paths; use the system jellyfin-server and the jellyfin-ffmpeg it depends on.
  sed -i \
    -e 's|^JELLYFIN = "/app/lib/jellyfin/jellyfin"$|JELLYFIN = "/usr/lib/jellyfin/jellyfin"|' \
    -e 's|^FFMPEG = "/app/bin/ffmpeg"$|FFMPEG = "/usr/lib/jellyfin-ffmpeg/ffmpeg"|' \
    src/integrations/jellyfin.py
  grep -q '^JELLYFIN = "/usr/lib/jellyfin/jellyfin"$' src/integrations/jellyfin.py
  grep -q '^FFMPEG = "/usr/lib/jellyfin-ffmpeg/ffmpeg"$' src/integrations/jellyfin.py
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
