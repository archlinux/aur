pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3838.gf2dff21
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3838.gf2dff21-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3838.gf2dff21/opencode-rune-git-0.0.0.dev.r3838.gf2dff21-1-x86_64.pkg.tar.zst")
sha256sums=('378e45f635076b983dc3a73104b3e0b92086d3ec74bf5341d8dceaf61191e015')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3838.gf2dff21-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
