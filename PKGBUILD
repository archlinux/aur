pkgname=opencode-git-bin
pkgver=2.6.7.r560.g324377c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r560.g324377c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r560.g324377c/opencode-git-2.6.7.r560.g324377c-1-x86_64.pkg.tar.zst")
sha256sums=('8da6c02c724525a9f64f256268896ed26e347e6faedf685def2d488e41e2225b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r560.g324377c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
