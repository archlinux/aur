pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7214.ge5dcffd
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7214.ge5dcffd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7214.ge5dcffd/opencode-desktop-git-2.7.0.dev.r7214.ge5dcffd-1-x86_64.pkg.tar.zst")
sha256sums=('6dd45c521c7f15e9d28cad75e1ecd1473cd6243e09c155f6722987569590d1e5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7214.ge5dcffd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
