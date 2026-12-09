pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3980.gdfcf8a5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3982.g0871ca6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3980.gdfcf8a5/opencode-rune-git-0.0.0.dev.r3982.g0871ca6-1-x86_64.pkg.tar.zst")
sha256sums=('ac2a492c9a04e6e03a28488df231d6825b3d4a90e42609d8b5b587c6f678469c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3982.g0871ca6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
