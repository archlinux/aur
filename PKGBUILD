pkgname=opencode-git-bin
pkgver=2.7.0.r182.gd57ba07
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r182.gd57ba07-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r182.gd57ba07/opencode-git-2.7.0.r182.gd57ba07-1-x86_64.pkg.tar.zst")
sha256sums=('95e0b3b6ebe2591d0e291baea053792cd1be624c71f34fe1d9bee26118f64a14')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r182.gd57ba07-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
