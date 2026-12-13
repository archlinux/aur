pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4914.gab42a0c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4914.gab42a0c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4914.gab42a0c/opencode-rune-git-0.0.0.dev.r4914.gab42a0c-1-x86_64.pkg.tar.zst")
sha256sums=('53bdbd1f6f1f0af2953779d0350811091e893cd5cd6aff66bb4b5616e30b5975')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4914.gab42a0c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
