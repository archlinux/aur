pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7157.gd46c83c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7157.gd46c83c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7157.gd46c83c/opencode-desktop-git-2.7.0.dev.r7157.gd46c83c-1-x86_64.pkg.tar.zst")
sha256sums=('783f224949ffee4824fbae38bd14282d76744b88e01645b4328ae65cd7925c9e')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7157.gd46c83c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
