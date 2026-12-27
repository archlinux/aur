pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7080.gb74329e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7080.gb74329e/opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst")
sha256sums=('be267e5ebc3af28b418d4415ecca2a8b14bb5c7dffb5fea643af18e86e876038')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
