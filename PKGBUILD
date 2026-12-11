pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4600.g004186d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4601.gdb29ddd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4600.g004186d/opencode-rune-git-0.0.0.dev.r4601.gdb29ddd-1-x86_64.pkg.tar.zst")
sha256sums=('4686313c9fa24f532be3b4a83b47e71be2f05037cae6f47a3901e27b724058df')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4601.gdb29ddd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
