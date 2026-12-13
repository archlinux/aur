pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4897.g7f00acd
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4897.g7f00acd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4897.g7f00acd/opencode-rune-git-0.0.0.dev.r4897.g7f00acd-1-x86_64.pkg.tar.zst")
sha256sums=('570f1c8c4f8190f805a3acd458cc8f449206132384ceb3b4cec19c75f036801a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4897.g7f00acd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
