pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6999.g6732689
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6999.g6732689-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6999.g6732689/opencode-desktop-git-2.6.7.dev.r6999.g6732689-1-x86_64.pkg.tar.zst")
sha256sums=('ddd4653a5fe6b380b9851d90f1620206af3557a0a287a0106db806cdc4053a2d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6999.g6732689-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
