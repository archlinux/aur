pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6986.g11c5652
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6986.g11c5652-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6986.g11c5652/opencode-desktop-git-2.6.7.dev.r6986.g11c5652-1-x86_64.pkg.tar.zst")
sha256sums=('b078bc1b44eeb5a1b6e2e05e24d8866979b333e1d3d931eb5e86dd8c17b2dddf')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6986.g11c5652-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
