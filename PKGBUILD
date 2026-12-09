pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4071.g5820a88
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4074.gefdbb8a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4071.g5820a88/opencode-rune-git-0.0.0.dev.r4074.gefdbb8a-1-x86_64.pkg.tar.zst")
sha256sums=('741f915f79dfb8ec8b2c8d230abc494b8ac466848cd302ec4c4edd4a93441638')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4074.gefdbb8a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
