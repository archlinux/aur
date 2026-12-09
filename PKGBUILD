pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3928.g1a07d81
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3929.g4f20aba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3928.g1a07d81/opencode-rune-git-0.0.0.dev.r3929.g4f20aba-1-x86_64.pkg.tar.zst")
sha256sums=('e4c636b790b31320e7cb511c38db9cd3200a65d32006126ec043bceb146730ad')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3929.g4f20aba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
