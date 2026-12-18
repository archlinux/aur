pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5700.gd38b621
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5700.gd38b621-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5700.gd38b621/opencode-desktop-git-2.6.3.dev.r5700.gd38b621-1-x86_64.pkg.tar.zst")
sha256sums=('a337caa4917594f39bb5f8a85a8261180b061b2e73a14a9f8adc5e8244e31821')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5700.gd38b621-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
