pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4211.g0acdcdc
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4212.gffdb533-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4211.g0acdcdc/opencode-rune-git-0.0.0.dev.r4212.gffdb533-1-x86_64.pkg.tar.zst")
sha256sums=('9baf8f2d6592da63b90cf38d72ee43867c6a80715dff327b1dbb8eaec5be4b3b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4212.gffdb533-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
