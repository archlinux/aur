pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3816.ga3cb631
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3816.ga3cb631-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3816.ga3cb631/opencode-rune-git-0.0.0.dev.r3816.ga3cb631-1-x86_64.pkg.tar.zst")
sha256sums=('1d78e033624a922b4811217c847a0ce23d57211dfff70fac630b4316a598a6be')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3816.ga3cb631-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
