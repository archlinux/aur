pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7109.gd7366ba
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7109.gd7366ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7109.gd7366ba/opencode-desktop-git-2.6.7.dev.r7109.gd7366ba-1-x86_64.pkg.tar.zst")
sha256sums=('c531a8680b68103e671d37dab41e919fad696660e852276781e24765f2840e8c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7109.gd7366ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
