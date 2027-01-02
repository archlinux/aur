pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7241.ga30004d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7241.ga30004d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7241.ga30004d/opencode-desktop-git-2.7.0.dev.r7241.ga30004d-1-x86_64.pkg.tar.zst")
sha256sums=('9ca4dcd52de03892716a41febbb65cd591003443362ff73a0e8f4338ffa3ea1b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7241.ga30004d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
