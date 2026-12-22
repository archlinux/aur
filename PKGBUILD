pkgname=opencode-git-bin
pkgver=2.6.7.r89.ge870651
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r89.ge870651-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r89.ge870651/opencode-git-2.6.7.r89.ge870651-1-x86_64.pkg.tar.zst")
sha256sums=('57f3fa7b45eb6e3dcaf87a89c24fdcb8ef4af583854de969b83ff611029fe4eb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r89.ge870651-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
