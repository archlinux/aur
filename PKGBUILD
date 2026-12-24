# SPDX-License-Identifier: AGPL-3.0-only
#
# The package of the AUR for ahk.
#
# It installs the prebuilt x86_64 Linux archive of the release, pinned to
# the SHA256 of the file it names. The sources of the project are at
# https://github.com/danalec/ahk, and the archive is the one the CI builds
# and smokes.
pkgname=ahk
pkgver=0.9.17
pkgrel=1
pkgdesc="An AutoHotkey interpreter written in Rust, with a desktop backend for driving a Linux machine"
arch=('x86_64')
url="https://github.com/danalec/ahk"
license=('AGPL-3.0-only' 'LicenseRef-Commercial')
depends=('glibc')
optdepends=('python: the program that draws the windows and the tray of a script' 'python-gobject: the bindings of Python for GTK, for the windows of a script' 'gtk3: the toolkit the windows of a script are drawn with')
provides=('ahk')
conflicts=('ahk-git')
options=('!strip')
source=("$pkgname-v$pkgver-x86_64-linux-gnu.tar.gz::https://github.com/danalec/ahk/releases/download/v$pkgver/$pkgname-v$pkgver-x86_64-linux-gnu.tar.gz")
sha256sums=('9dc1a50ae1059306a0be0be81f9c8c944ff33db93d049fb7fd8d6b0391a4481c')

package() {
  cd "$pkgname-v$pkgver-x86_64-linux-gnu"
  # The binary lives under /usr/lib/ahk with the two programs that draw the
  # windows and the tray beside it, and /usr/bin/ahk is a link: the runner
  # looks for them beside the file it was started from (/proc/self/exe is
  # the real file, not the link), and a Gui of a script without them
  # refuses.
  install -Dm755 ahk "$pkgdir/usr/lib/ahk/ahk"
  install -Dm755 helper/ahk-gui.py "$pkgdir/usr/lib/ahk/helper/ahk-gui.py"
  install -Dm755 helper/ahk-tray.py "$pkgdir/usr/lib/ahk/helper/ahk-tray.py"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/ahk/ahk "$pkgdir/usr/bin/ahk"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f LICENSE-COMMERCIAL ]; then
    install -Dm644 LICENSE-COMMERCIAL "$pkgdir/usr/share/licenses/$pkgname/LICENSE-COMMERCIAL"
  fi
  # The icons of the theme: the archive of 0.3.2 has none, and the ones
  # after it carry the set of PNGs that the theme of the desktop takes
  # (`share/icons/hicolor/<size>x<size>/apps/ahk.png`).
  if [ -d share/icons ]; then
    cp -r share/icons "$pkgdir/usr/share/"
  fi
  # The entry of the menu: it names the icon of the theme.
  if [ -f share/applications/ahk.desktop ]; then
    install -Dm644 share/applications/ahk.desktop "$pkgdir/usr/share/applications/ahk.desktop"
  fi
}
