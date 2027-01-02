pkgname=opencode-git-bin
pkgver=2.7.0.r372.gc90b530
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r372.gc90b530-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r372.gc90b530/opencode-git-2.7.0.r372.gc90b530-1-x86_64.pkg.tar.zst")
sha256sums=('46266cb320de88229ec1e47251d3d1f31452b6ebea8bde034769d5801df2e0fb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r372.gc90b530-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
