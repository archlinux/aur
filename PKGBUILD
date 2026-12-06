pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3772.ge735173
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3773.ge845a66-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3772.ge735173/opencode-rune-git-0.0.0.dev.r3773.ge845a66-1-x86_64.pkg.tar.zst")
sha256sums=('88823d80e8ccedba36c21040b1de0388eb3a70acff3d3b7172848fbbfbbbf4e9')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3773.ge845a66-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
