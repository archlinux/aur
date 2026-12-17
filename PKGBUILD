pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5363.gdc7b1fd8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5367.g2efd5ee-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5363.gdc7b1fd8/opencode-desktop-git-2.5.1.dev.r5367.g2efd5ee-1-x86_64.pkg.tar.zst")
sha256sums=('986a356221e057fa7707ef8196e273445110b45b832f1d30995a420bf9696117')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5367.g2efd5ee-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
