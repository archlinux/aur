pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7166.gee6c56d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7166.gee6c56d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7166.gee6c56d/opencode-desktop-git-2.7.0.dev.r7166.gee6c56d-1-x86_64.pkg.tar.zst")
sha256sums=('69e876b07fd9b4ebef4dae4ff8dc1120beea57ce5afa7b0c2e23ad18e1306b9a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7166.gee6c56d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
