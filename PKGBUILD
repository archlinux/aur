pkgname=opencode-git-bin
pkgver=2.7.0.r364.g7678631
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r364.g7678631-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r364.g7678631/opencode-git-2.7.0.r364.g7678631-1-x86_64.pkg.tar.zst")
sha256sums=('81d3fd8dc612878b097492193dc6bf3514fe3b376537abe7284425f36c79fe62')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r364.g7678631-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
