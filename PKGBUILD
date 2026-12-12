pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4729.g4c07ee5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4729.g4c07ee5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4729.g4c07ee5/opencode-rune-git-0.0.0.dev.r4729.g4c07ee5-1-x86_64.pkg.tar.zst")
sha256sums=('0dfdd9e3a7f1323e408b9120cc368521a913632b1efa0cac6e4e548ac9a54e58')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4729.g4c07ee5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
