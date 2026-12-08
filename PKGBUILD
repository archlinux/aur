pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3893.g5f1086e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3893.g5f1086e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3893.g5f1086e/opencode-rune-git-0.0.0.dev.r3893.g5f1086e-1-x86_64.pkg.tar.zst")
sha256sums=('2b10c096ad195b3fb8612c656ba7223d8d2e2d0ce23c41c12faea850d433ed60')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3893.g5f1086e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
