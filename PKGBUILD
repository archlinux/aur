pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4219.ge5149af
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4219.ge5149af-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4219.ge5149af/opencode-rune-git-0.0.0.dev.r4219.ge5149af-1-x86_64.pkg.tar.zst")
sha256sums=('d6bd7d3beb6a201e4cfda217d0cd3c6ac99de588f1bc40613836463e2988e4c1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4219.ge5149af-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
