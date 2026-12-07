pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3834.g171e29e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3834.g171e29e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3834.g171e29e/opencode-rune-git-0.0.0.dev.r3834.g171e29e-1-x86_64.pkg.tar.zst")
sha256sums=('c6645c2b5354c92988e9942137fbc38e22cb6efdc8c8679d6ce8ecb59d93d3df')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3834.g171e29e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
