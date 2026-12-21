pkgname=opencode-git-bin
pkgver=2.6.6.r327.g865937c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r327.g865937c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r327.g865937c/opencode-git-2.6.6.r327.g865937c-1-x86_64.pkg.tar.zst")
sha256sums=('3c238ace2f8d25c01f9dbdcc6fe23852464d6aac76ab2dd775c26f8fe06f3712')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r327.g865937c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
