pkgname=opencode-git-bin
pkgver=2.6.7.r372.gb1bb6ba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r372.gb1bb6ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r372.gb1bb6ba/opencode-git-2.6.7.r372.gb1bb6ba-1-x86_64.pkg.tar.zst")
sha256sums=('80427e8212e3d96c9afa67e3eb875c01c6a2f64985cabcb54cd9dc2267ac33bf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r372.gb1bb6ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
