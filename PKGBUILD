pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5470.g1486323
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5473.g1427dd4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5470.g1486323/opencode-desktop-git-2.6.3.dev.r5473.g1427dd4-1-x86_64.pkg.tar.zst")
sha256sums=('d07fbf924eca021d9e3d3f1b0504870d4386ea137eb7f77d8f59bb8ec480974e')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5473.g1427dd4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
