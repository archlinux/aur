pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4261.g1bcb213
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4264.gc2bd463-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4261.g1bcb213/opencode-rune-git-0.0.0.dev.r4264.gc2bd463-1-x86_64.pkg.tar.zst")
sha256sums=('2aabcd667c186e8d13bbffa1ee6d62e2af67ebba9221d9b0970a7d6032b1b3bc')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4264.gc2bd463-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
