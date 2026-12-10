pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4183.g7967832
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4183.g7967832-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4183.g7967832/opencode-rune-git-0.0.0.dev.r4183.g7967832-1-x86_64.pkg.tar.zst")
sha256sums=('4b0e7f3d4196e70867ab61ff2ca0f1d2a35f0e73506b4ee21d7603a9f0c14031')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4183.g7967832-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
