pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4891.g3164889
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4891.g3164889-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4891.g3164889/opencode-rune-git-0.0.0.dev.r4891.g3164889-1-x86_64.pkg.tar.zst")
sha256sums=('5e3508d492bf28a5a420284f5b66307977c404d1b73184343f3d3f0d7ad23970')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4891.g3164889-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
