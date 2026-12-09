pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4152.g47b02c0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4153.ga7a4e1f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4152.g47b02c0/opencode-rune-git-0.0.0.dev.r4153.ga7a4e1f-1-x86_64.pkg.tar.zst")
sha256sums=('8c91669f27885fbb2a9c751e3b434732ce06ee9594509fec51a26ad57122203a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4153.ga7a4e1f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
