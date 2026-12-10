pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4453.g55f6b43
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4455.g75b19c1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4453.g55f6b43/opencode-rune-git-0.0.0.dev.r4455.g75b19c1-1-x86_64.pkg.tar.zst")
sha256sums=('6975b9c32831a176d86793d890b0e054b2c0fda426c26171ede05b342e9ec895')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4455.g75b19c1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
