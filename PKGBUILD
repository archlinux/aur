pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7082.g324377c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7082.g324377c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7082.g324377c/opencode-desktop-git-2.6.7.dev.r7082.g324377c-1-x86_64.pkg.tar.zst")
sha256sums=('9f5c3c5d215f2adf81045a543221db0679b08722256d085bbf0d5627d7549b1f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7082.g324377c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
