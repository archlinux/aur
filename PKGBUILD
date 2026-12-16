pkgname=opencode-git-bin
pkgver=2.5.1.r5795.g907357b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5795.g907357b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5795.g907357b/opencode-git-2.5.1.r5795.g907357b-1-x86_64.pkg.tar.zst")
sha256sums=('f944bda888b43672cc351c23208c5dd4723075a4bc686ea3ead438c3fd2c321e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5795.g907357b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
