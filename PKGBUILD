pkgname=opencode-git-bin
pkgver=2.5.1.r5457.g6eb077c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5457.g6eb077c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5457.g6eb077c/opencode-git-2.5.1.r5457.g6eb077c-1-x86_64.pkg.tar.zst")
sha256sums=('1ff723f43871da0718825261fb7da0511d7a3b828349e02cb1c55fecb9947761')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5457.g6eb077c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
