# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>
#
# The release workflow (.gitea/workflows/release.yml) fills in pkgver and
# b2sums from the tag it builds and pushes this to the AUR.

pkgname=owlshot-bin
_pkgname=owlshot
pkgver=0.6.0
pkgrel=1
pkgdesc='Wayland screenshot picker for mango and niri: freeze every output, pick a region, window or monitor, then save, copy or annotate (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlshot'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon wl-clipboard)
optdepends=('mangowm: window snapping and the window list through mmsg'
            'niri: window snapping and the window list through niri msg'
            'satty: the Annotate action'
            'libnotify: a notification after each action'
            'glib2: follow the gsettings color-scheme (neon/aeon)'
            'otf-geist-mono-nerd: the font the design is drawn in')
# The prebuilt binary is a release build without debug info; without this
# makepkg splits its symbols into an owlshot-bin-debug nobody needs.
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('a0de465db9b646b069bab1871850d0de5bcde4a49380d173341ca8eb8ff8ab1cb6c0f11e2975faa14fc9e78980d5e2a5fa1b1c5684eef9d71ef22c3cf58b011a')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlshot "$pkgdir/usr/bin/owlshot"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
