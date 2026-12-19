pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5979.gf1125d3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5979.gf1125d3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5979.gf1125d3/opencode-desktop-git-2.6.4.dev.r5979.gf1125d3-1-x86_64.pkg.tar.zst")
sha256sums=('9ed0fe492df6a214b5c53f4ce53eb2fff1660e35d29a10f4042c58a5d35fcffe')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5979.gf1125d3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
