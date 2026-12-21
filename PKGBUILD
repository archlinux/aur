pkgname=opencode-git-bin
pkgver=2.6.6.r549.g2078b72
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r549.g2078b72-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r549.g2078b72/opencode-git-2.6.6.r549.g2078b72-1-x86_64.pkg.tar.zst")
sha256sums=('e0a5768ec606fe66f50eef236646a05ff0e0a0c0a407094cc521f3c794c26832')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r549.g2078b72-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
