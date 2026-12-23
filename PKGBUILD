pkgname=opencode-git-bin
pkgver=2.6.7.r248.ge6f714d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r248.ge6f714d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r248.ge6f714d/opencode-git-2.6.7.r248.ge6f714d-1-x86_64.pkg.tar.zst")
sha256sums=('03ee7bb3b21552436ecb846936873d8546eb0356817c951dee8e21a5abc5c290')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r248.ge6f714d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
