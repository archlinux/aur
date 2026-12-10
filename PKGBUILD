pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4269.g396a3d3
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4270.g090ab38-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4269.g396a3d3/opencode-rune-git-0.0.0.dev.r4270.g090ab38-1-x86_64.pkg.tar.zst")
sha256sums=('6716ca93dcef7b079cf675366f8c983e7ffdf92c0410f63ff8fd74d7e917c7a8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4270.g090ab38-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
