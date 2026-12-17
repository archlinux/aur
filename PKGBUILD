pkgname=opencode-git-bin
pkgver=2.6.0.r30.g78337fc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r30.g78337fc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r30.g78337fc/opencode-git-2.6.0.r30.g78337fc-1-x86_64.pkg.tar.zst")
sha256sums=('1d302484fc295e81b62fcdb3855f8f2dccab6297610e05efb90d5c76fa6f0015')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r30.g78337fc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
