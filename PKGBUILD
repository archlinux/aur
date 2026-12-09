pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4094.gc5871e4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4094.gc5871e4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4094.gc5871e4/opencode-rune-git-0.0.0.dev.r4094.gc5871e4-1-x86_64.pkg.tar.zst")
sha256sums=('dcb0f2f094c9dc3aa13cdc396042dfae0a71d9c6f700e5b17c6897e6a80d2ae4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4094.gc5871e4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
