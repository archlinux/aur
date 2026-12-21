pkgname=opencode-git-bin
pkgver=2.6.6.r264.g1a1affd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r264.g1a1affd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r264.g1a1affd/opencode-git-2.6.6.r264.g1a1affd-1-x86_64.pkg.tar.zst")
sha256sums=('b029a1f68a27d602562fad3d7cd11c50dc8a7c4688a0f232f4333347d2ef8c39')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r264.g1a1affd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
