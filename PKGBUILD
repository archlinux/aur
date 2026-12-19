pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6108.g7668a91
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6108.g7668a91-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6108.g7668a91/opencode-desktop-git-2.6.5.dev.r6108.g7668a91-1-x86_64.pkg.tar.zst")
sha256sums=('758636be7d22e81381fa3de92c3710659d3409093b4d1b8ecdc02d12059bfbcf')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6108.g7668a91-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
