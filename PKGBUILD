pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6609.g76735da
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6609.g76735da-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6609.g76735da/opencode-desktop-git-2.6.6.dev.r6609.g76735da-1-x86_64.pkg.tar.zst")
sha256sums=('2d9d1000e8cda3f687977668e7e661c16ff9529e73d8a5a3f607c9184075d2dc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6609.g76735da-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
