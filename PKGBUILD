pkgname=opencode-git-bin
pkgver=2.6.7.r705.g6a9f2e2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r705.g6a9f2e2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r705.g6a9f2e2/opencode-git-2.6.7.r705.g6a9f2e2-1-x86_64.pkg.tar.zst")
sha256sums=('549e81dd2aa34269917e160246488f21ed5a40061bb121efd8df79c1f8d152df')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r705.g6a9f2e2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
