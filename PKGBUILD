pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6644.g7c13421
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6644.g7c13421-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6644.g7c13421/opencode-desktop-git-2.6.6.dev.r6644.g7c13421-1-x86_64.pkg.tar.zst")
sha256sums=('e687ccb8d7b270c8e6b877646a88c96c67e83f6264d1526bcf95d9e9c53301f3')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6644.g7c13421-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
