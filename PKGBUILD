pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4203.g66b0ced
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4204.g4970e63-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4203.g66b0ced/opencode-rune-git-0.0.0.dev.r4204.g4970e63-1-x86_64.pkg.tar.zst")
sha256sums=('c77934d6845542804136a8b45110be203b99d3aeb77b8db812ffb325646e34ff')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4204.g4970e63-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
