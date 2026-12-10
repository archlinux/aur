pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4244.g7440792
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4246.g6760922-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4244.g7440792/opencode-rune-git-0.0.0.dev.r4246.g6760922-1-x86_64.pkg.tar.zst")
sha256sums=('d3788b700cabaa0c41a21d776ce913763c98e2a153d4e475d722d2cf727078a6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4246.g6760922-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
