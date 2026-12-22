pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6996.g477babb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6996.g477babb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6996.g477babb/opencode-desktop-git-2.6.7.dev.r6996.g477babb-1-x86_64.pkg.tar.zst")
sha256sums=('b87728076f10c46134419efabae4863f7fe8133888ab4387a953ac52941ca62c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6996.g477babb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
