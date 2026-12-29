pkgname=opencode-git-bin
pkgver=2.6.7.r706.gbcbf7e7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r706.gbcbf7e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r706.gbcbf7e7/opencode-git-2.6.7.r706.gbcbf7e7-1-x86_64.pkg.tar.zst")
sha256sums=('e4e9cef563e42837c30220b74e76ec6081e7bbeaf507653084a82944dab66abb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r706.gbcbf7e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
