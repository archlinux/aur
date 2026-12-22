pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6955.geb73779
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6955.geb73779-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6955.geb73779/opencode-desktop-git-2.6.7.dev.r6955.geb73779-1-x86_64.pkg.tar.zst")
sha256sums=('e04a417388688081ab6fe592d629eb6cf4a3d4dacee779fa5d5a74d9cf331f13')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6955.geb73779-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
