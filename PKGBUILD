pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7188.g83f72bb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7188.g83f72bb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7188.g83f72bb/opencode-desktop-git-2.7.0.dev.r7188.g83f72bb-1-x86_64.pkg.tar.zst")
sha256sums=('ec237efcdf132d94cf3a0fe76410b1ace14b091e3d6a92f4a4cda6949ef89401')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7188.g83f72bb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
