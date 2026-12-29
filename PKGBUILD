pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7122.g0d4c90b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7122.g0d4c90b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7122.g0d4c90b/opencode-desktop-git-2.6.7.dev.r7122.g0d4c90b-1-x86_64.pkg.tar.zst")
sha256sums=('b537912c2d98873e07aa4cd8cd6c98bf8897c6de40f26263f1524722ce291edf')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7122.g0d4c90b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
