pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5195.g54d779b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5195.g54d779b/opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst")
sha256sums=('338785fb36ec183a46b04b47e6868ea7088b97127b15a4c08742bdb33161ce68')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
