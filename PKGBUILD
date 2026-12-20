pkgname=opencode-git-bin
pkgver=2.6.6.r98.gcabb35c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r98.gcabb35c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r98.gcabb35c/opencode-git-2.6.6.r98.gcabb35c-1-x86_64.pkg.tar.zst")
sha256sums=('a935d946c6f40c5872e2d06e6f40c796f2e27988c82409323c03239b10b54e9f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r98.gcabb35c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
