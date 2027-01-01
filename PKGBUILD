pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7223.g9e070f8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7223.g9e070f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7223.g9e070f8/opencode-desktop-git-2.7.0.dev.r7223.g9e070f8-1-x86_64.pkg.tar.zst")
sha256sums=('4dd1fc7de38d3800f229667df7c38fb9d53b600dfd27d5c49ccdb8a58d10a04c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7223.g9e070f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
