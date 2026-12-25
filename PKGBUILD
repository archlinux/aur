pkgname=opencode-git-bin
pkgver=2.6.7.r359.gb5c86a1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r359.gb5c86a1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r359.gb5c86a1/opencode-git-2.6.7.r359.gb5c86a1-1-x86_64.pkg.tar.zst")
sha256sums=('f657753a3108b02f1de3fec29c9524893ca276c0ebd6a7d7be7a682d3c21554f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r359.gb5c86a1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
