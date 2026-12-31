pkgname=opencode-git-bin
pkgver=2.7.0.r193.gfc212e6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r193.gfc212e6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r193.gfc212e6/opencode-git-2.7.0.r193.gfc212e6-1-x86_64.pkg.tar.zst")
sha256sums=('28dbc4750ae05b876cf9bc9521e173ac1ae150a31e9ebc1b7972811c0946eb38')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r193.gfc212e6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
