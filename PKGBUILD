pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3798.g7d4bddf
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3798.g7d4bddf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3798.g7d4bddf/opencode-rune-git-0.0.0.dev.r3798.g7d4bddf-1-x86_64.pkg.tar.zst")
sha256sums=('31501c411ebdf0e287cb2d9cc79a539c9ac9826546acdd73bf898d7d5e16c3f1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3798.g7d4bddf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
