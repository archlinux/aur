pkgname=opencode-git-bin
pkgver=2.6.3.r25.gf7b038c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r25.gf7b038c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r25.gf7b038c/opencode-git-2.6.3.r25.gf7b038c-1-x86_64.pkg.tar.zst")
sha256sums=('fe788418ac0f523d49ce2c6383124e9236c33527347fab79ed93e16c7606c4c2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r25.gf7b038c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
