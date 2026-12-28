pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7089.gdc58e98
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7089.gdc58e98-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7089.gdc58e98/opencode-desktop-git-2.6.7.dev.r7089.gdc58e98-1-x86_64.pkg.tar.zst")
sha256sums=('409a9dfce4b2ca64ba9c90d6adf96662a801742a18b0bc44805d34f993e9ce32')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7089.gdc58e98-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
