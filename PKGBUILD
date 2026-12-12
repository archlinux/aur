pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4788.g46c40a2
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4789.g04dd4e8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4788.g46c40a2/opencode-rune-git-0.0.0.dev.r4789.g04dd4e8-1-x86_64.pkg.tar.zst")
sha256sums=('823e950af558af242e14012605de223f300eb90d5d942873da836369cc768799')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4789.g04dd4e8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
