pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3821.gd17a711
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3821.gd17a711-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3821.gd17a711/opencode-rune-git-0.0.0.dev.r3821.gd17a711-1-x86_64.pkg.tar.zst")
sha256sums=('448927de80932f7afa0d9c77b4a6dc1288550c4a5a1bc93317127bb5c13e9c14')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3821.gd17a711-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
