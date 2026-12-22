pkgname=opencode-git-bin
pkgver=2.6.6.r687.gad68dd7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r687.gad68dd7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r687.gad68dd7/opencode-git-2.6.6.r687.gad68dd7-1-x86_64.pkg.tar.zst")
sha256sums=('ff002d6498dc6cb7496d787fd6f72ec292be594a1d4e1dba0fd61e6ae82e2c71')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r687.gad68dd7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
