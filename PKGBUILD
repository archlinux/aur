pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4758.g89e54ce
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4758.g89e54ce-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4758.g89e54ce/opencode-rune-git-0.0.0.dev.r4758.g89e54ce-1-x86_64.pkg.tar.zst")
sha256sums=('7db8f48ba419af9d75dd282f942221650254896cba2440d7b1de7037a56457e1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4758.g89e54ce-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
