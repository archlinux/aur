pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7080.gb74329e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7080.gb74329e/opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst")
sha256sums=('5b5cd7e862dd93f2e9aa6f0db01a13d2e74c4ff7dd993e13d2e45171ca268dc6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7080.gb74329e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
