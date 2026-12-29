# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation/Mesmerize>
# Mesmerize's desktop widgets and their edit mode: right-click the desktop, "Edit widgets" (that entry is in mesmerize-cosmic-files).
# The widgets are drawn by eww; the source is widgets/ of the Mesmerize repository, pinned below.
# Standalone copy of packaging/mesmerize-widgets/PKGBUILD for the AUR: the source is fetched from GitHub, nothing local is needed.
pkgname=mesmerize-widgets
pkgver=0.6.3
pkgrel=1
pkgdesc='Desktop widgets you drag, resize and set up with the mouse (drawn by eww), with calendar reminders'
arch=(x86_64)
url='https://github.com/TheAssFoundation/Mesmerize'
license=(GPL-3.0-only)
depends=(eww gtk3 gtk-layer-shell python python-gobject python-cairo gdk-pixbuf2 libnotify systemd wireplumber libpulse)
makedepends=(git gcc make pkgconf)
checkdepends=(desktop-file-utils)
optdepends=('mesmerize-cosmic-files: "Edit widgets" in the desktop menu'
            'mesmerize-videos: moving wallpapers for the wallpaper widget'
            'noto-fonts: the moon in "Sun and moon"'
            'steam: the recent games')
_commit=2bdbd83de332e9b9331843ca12e4c2dc9d1d911d
source=("git+https://github.com/TheAssFoundation/Mesmerize.git#commit=$_commit")
sha256sums=('SKIP')

build() {
  make -C "$srcdir/Mesmerize/widgets/frontend/native" B="$srcdir/native"
}

check() {
  cd "$srcdir/Mesmerize/widgets/frontend"
  PYTHONDONTWRITEBYTECODE=1 python3 -W ignore -m unittest discover -s tests
  desktop-file-validate net.mesmerize.Widgets.desktop
}

package() {
  local own=$pkgdir/usr/lib/mesmerize-widgets
  cd "$srcdir/Mesmerize/widgets"
  install -Dm755 frontend/mesmerize-widgets "$srcdir/native/mesmerize-widgets-feed" -t "$own"
  install -Dm755 "$srcdir/native/libmesmerize-eww-place.so" -t "$own"
  install -Dm644 frontend/mesmerize_widgets/*.py -t "$own/mesmerize_widgets"
  python3 -m compileall -q -s "$pkgdir" -p / --invalidation-mode unchecked-hash "$own/mesmerize_widgets"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/mesmerize-widgets/mesmerize-widgets "$pkgdir/usr/bin/mesmerize-widgets"
  install -Dm644 eww/eww.yuck eww/eww.scss eww/catalog.json -t "$pkgdir/usr/share/mesmerize/widgets"
  install -Dm644 eww/mesmerize-widgets.service -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 frontend/net.mesmerize.Widgets.desktop -t "$pkgdir/usr/share/applications"
}
