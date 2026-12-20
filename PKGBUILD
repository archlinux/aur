pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6190.g08bf055
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6190.g08bf055-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6190.g08bf055/opencode-desktop-git-2.6.6.dev.r6190.g08bf055-1-x86_64.pkg.tar.zst")
sha256sums=('49c070f1467e8c1828072bcfdc73b50bba08716fec7a54ae082797b2a79fb844')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6190.g08bf055-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
