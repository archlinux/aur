pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5487.g0ebc654
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5487.g0ebc654-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5487.g0ebc654/opencode-desktop-git-2.6.3.dev.r5487.g0ebc654-1-x86_64.pkg.tar.zst")
sha256sums=('efb322a5aeec9b5467fb48558034625f27a67bca714048ce5d96ecb307d349db')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5487.g0ebc654-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
