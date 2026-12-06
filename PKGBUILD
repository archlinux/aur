# Maintainer: Federico Cerruti <cerruti.federico@gmail.com>

pkgname=chelsea
# The original project (riyaniii/Chelsea) stopped after 0.3.0. This builds a
# pinned snapshot of its continuation, chelsea-bridge, which has no releases
# yet. pkgver follows `git describe`: 0.3.0 plus N commits at commit G.
_commit=4b0edb8d1522b3547a52e4abc0fcdbb1c895432f
pkgver=0.3.0.r33.g4b0edb8
pkgrel=1
pkgdesc='Discover and watch movies and series from your Stremio addons (libadwaita, built-in mpv player)'
arch=('any')
url='https://github.com/springcommit/chelsea-bridge'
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('f5a51b48623d629d1bd0a24ad114825fe24358559af9ef0d7a6abff90230dcb9')

prepare() {
  cd chelsea-bridge-$_commit
  # Launcher defaults, all still overridable from the environment:
  # - the GL renderer for the mpv video widget, as the Flatpak uses
  # - the system jellyfin-server (and the jellyfin-ffmpeg it depends on) for
  #   the Stash page, instead of the Flatpak's /app paths
  sed -i "/^sys.path.insert(1, pkgdatadir)/a\\
os.environ.setdefault('GSK_RENDERER', 'gl')\\
os.environ.setdefault('CHELSEA_JELLYFIN', '/usr/lib/jellyfin/jellyfin')\\
os.environ.setdefault('CHELSEA_FFMPEG', '/usr/lib/jellyfin-ffmpeg/ffmpeg')" src/chelsea.in
  grep -q CHELSEA_FFMPEG src/chelsea.in
  grep -rq 'os.environ.get("CHELSEA_JELLYFIN"' src/integrations
  grep -rq 'os.environ.get("CHELSEA_FFMPEG"' src/integrations
}

build() {
  # meson silently reuses an existing build dir, even one from an older pkgver
  rm -rf build
  arch-meson chelsea-bridge-$_commit build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
