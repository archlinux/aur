pkgname=opencode-git-bin
pkgver=2.7.0.r184.g6208e25
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r184.g6208e25-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r184.g6208e25/opencode-git-2.7.0.r184.g6208e25-1-x86_64.pkg.tar.zst")
sha256sums=('baaf77d4fa97c9da402f593395da3692971de154ae82db20c1e1d860e274bab1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r184.g6208e25-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
