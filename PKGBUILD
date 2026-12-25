pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7021.g2b6fbdf
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7021.g2b6fbdf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7021.g2b6fbdf/opencode-desktop-git-2.6.7.dev.r7021.g2b6fbdf-1-x86_64.pkg.tar.zst")
sha256sums=('8f23e17dd3443340120a99796f120fc2bacb78c30a12c30a3ad2e0d52e097954')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7021.g2b6fbdf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
