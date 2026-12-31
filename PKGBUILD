pkgname=opencode-git-bin
pkgver=2.7.0.r198.g7daf7e7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r198.g7daf7e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r198.g7daf7e7/opencode-git-2.7.0.r198.g7daf7e7-1-x86_64.pkg.tar.zst")
sha256sums=('328cd4b67aa7bde7658a4fd2dced747da75ea651e1e5bc94c92216c880bef64f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r198.g7daf7e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
