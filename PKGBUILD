pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5281.gbf52d84
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5288.g1af0071-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5281.gbf52d84/opencode-desktop-git-2.5.1.dev.r5288.g1af0071-1-x86_64.pkg.tar.zst")
sha256sums=('4b53794b81ae595b5f2cf72a41b525ddf2a6bc0dddd4e198b4606bb8dc29b426')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5288.g1af0071-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
