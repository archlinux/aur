pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3825.ga0bd863
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3825.ga0bd863-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3825.ga0bd863/opencode-rune-git-0.0.0.dev.r3825.ga0bd863-1-x86_64.pkg.tar.zst")
sha256sums=('70e1447794fa63b33821836aefd108ec146cecaad26bce567a58379755ddd2c7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3825.ga0bd863-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
