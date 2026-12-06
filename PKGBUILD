pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3755.gfdb8a74
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3755.gfdb8a74-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3755.gfdb8a74/opencode-rune-git-0.0.0.dev.r3755.gfdb8a74-1-x86_64.pkg.tar.zst")
sha256sums=('afdc2ca719858eda1dea18b863a900cc7f06b18280b748e3b21af34a729498c8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3755.gfdb8a74-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
