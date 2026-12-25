pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7019.gfe8458b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7019.gfe8458b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7019.gfe8458b/opencode-desktop-git-2.6.7.dev.r7019.gfe8458b-1-x86_64.pkg.tar.zst")
sha256sums=('0bb6a28efe7078ae26e8dad5833a208441d0e6972a4b900b2608be9fdd39ca56')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7019.gfe8458b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
