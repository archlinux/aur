pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4285.g3d3ea5c
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4285.g3d3ea5c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4285.g3d3ea5c/opencode-rune-git-0.0.0.dev.r4285.g3d3ea5c-1-x86_64.pkg.tar.zst")
sha256sums=('95f1d86e26fbede62e234938139831b85959c1ca2b13dd06f450feeebe5f174d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4285.g3d3ea5c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
