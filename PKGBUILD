pkgname=opencode-git-bin
pkgver=2.6.1.r33.g81e0162
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r33.g81e0162-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r33.g81e0162/opencode-git-2.6.1.r33.g81e0162-1-x86_64.pkg.tar.zst")
sha256sums=('a6325882d32051471cb73b3eb9d9858ffc7bc265be53c13db2e6f6c3aa26a858')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r33.g81e0162-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
