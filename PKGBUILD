pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6053.g7cf6b60
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6053.g7cf6b60-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6053.g7cf6b60/opencode-desktop-git-2.6.4.dev.r6053.g7cf6b60-1-x86_64.pkg.tar.zst")
sha256sums=('5544a3dd1d54580d1377df3895f8af0de00b5ca4c6b7e630383292ee9bf168c9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6053.g7cf6b60-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
