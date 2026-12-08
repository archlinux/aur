pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3896.gcfc0076
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3896.gcfc0076-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3896.gcfc0076/opencode-rune-git-0.0.0.dev.r3896.gcfc0076-1-x86_64.pkg.tar.zst")
sha256sums=('d19c45e413c5dc7f14c6788625b4901d7840fad5d0bc08038f5ef3a39f52a455')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3896.gcfc0076-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
