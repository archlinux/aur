pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6680.g5ca5628
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6680.g5ca5628-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6680.g5ca5628/opencode-desktop-git-2.6.6.dev.r6680.g5ca5628-1-x86_64.pkg.tar.zst")
sha256sums=('c0b1f8d8d935a26d40b374c73c3ad590b3b15560a948972ccedd82aabd1edf4f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6680.g5ca5628-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
