pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3869.g5f79006
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3869.g5f79006-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3869.g5f79006/opencode-rune-git-0.0.0.dev.r3869.g5f79006-1-x86_64.pkg.tar.zst")
sha256sums=('2aad48d80c87c6fa59350d00e6648ac56671a033b1379980fb0d120dc46cf28a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3869.g5f79006-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
