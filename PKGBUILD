pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4935.g5e4e29e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4935.g5e4e29e/opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst")
sha256sums=('3403a5d9faf53d4112ddce35600e78a5b81da4bca07994f9455b20f7b6aff776')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4935.g5e4e29e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
