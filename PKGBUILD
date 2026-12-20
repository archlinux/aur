pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6155.g22aa6e7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6155.g22aa6e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6155.g22aa6e7/opencode-desktop-git-2.6.5.dev.r6155.g22aa6e7-1-x86_64.pkg.tar.zst")
sha256sums=('4b485d99176e24858047a05646ab1d479023551d0b396bb0f2a01511461672b5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6155.g22aa6e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
