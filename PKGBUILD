pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6897.g6374741
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6897.g6374741-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6897.g6374741/opencode-desktop-git-2.6.7.dev.r6897.g6374741-1-x86_64.pkg.tar.zst")
sha256sums=('f5d9028a2e25b6eb8481c4193c3554d3b6f052bea964518dbb788554af59cfb0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6897.g6374741-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
