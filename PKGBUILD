pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7083.gfda77de
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7083.gfda77de-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7083.gfda77de/opencode-desktop-git-2.6.7.dev.r7083.gfda77de-1-x86_64.pkg.tar.zst")
sha256sums=('6dc4a70a38ca1d8695f6f553a227063bd7767f6f2d9d33fb1f621272f5d93461')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7083.gfda77de-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
