pkgname=opencode-git-bin
pkgver=2.5.1.r5429.gb58bfdc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5429.gb58bfdc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5429.gb58bfdc/opencode-git-2.5.1.r5429.gb58bfdc-1-x86_64.pkg.tar.zst")
sha256sums=('d354e1c4bdb477cc70e331fa44657ab5fe838febf667d64d30c10264dfad85c7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5429.gb58bfdc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
