pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6809.ge03be79
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6809.ge03be79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6809.ge03be79/opencode-desktop-git-2.6.6.dev.r6809.ge03be79-1-x86_64.pkg.tar.zst")
sha256sums=('db6a1d15aa35525122735a9d45615476e632542c30beea2044b0e723c8d0cd77')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6809.ge03be79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
