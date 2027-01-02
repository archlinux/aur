pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7251.g80d1fd9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7251.g80d1fd9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7251.g80d1fd9/opencode-desktop-git-2.7.0.dev.r7251.g80d1fd9-1-x86_64.pkg.tar.zst")
sha256sums=('3f086fa6c4d0fcd7503d1fd17ef121b74d4289e809c3edaf3fdcd54f17c6cf09')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7251.g80d1fd9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
