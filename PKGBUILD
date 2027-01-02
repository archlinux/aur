pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7232.g98184b2
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7232.g98184b2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7232.g98184b2/opencode-desktop-git-2.7.0.dev.r7232.g98184b2-1-x86_64.pkg.tar.zst")
sha256sums=('ef0e55097d4afcfdd7913c18e0fe5c01a65c1b3c242430d3d1495993e5c7d687')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7232.g98184b2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
