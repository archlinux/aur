pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3839.g40afcc6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3839.g40afcc6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3839.g40afcc6/opencode-rune-git-0.0.0.dev.r3839.g40afcc6-1-x86_64.pkg.tar.zst")
sha256sums=('8125135c9cdfa777b78f5c16517a9354b954de9c70bce5ce59645bc7010e04a6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3839.g40afcc6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
