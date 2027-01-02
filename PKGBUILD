pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7246.g47172f6
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7246.g47172f6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7246.g47172f6/opencode-desktop-git-2.7.0.dev.r7246.g47172f6-1-x86_64.pkg.tar.zst")
sha256sums=('4e84bb7562c119fef022ac4f5d086c7bd736cb991e102ef5ad8d9a7c821ee70c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7246.g47172f6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
