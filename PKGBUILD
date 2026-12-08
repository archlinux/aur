pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3892.g4ad75d1
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3892.g4ad75d1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3892.g4ad75d1/opencode-rune-git-0.0.0.dev.r3892.g4ad75d1-1-x86_64.pkg.tar.zst")
sha256sums=('ea8c1fd7950febac5af39197003f87825ddbb5017004bea014ed832b423d24dd')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3892.g4ad75d1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
