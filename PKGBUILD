pkgname=opencode-git-bin
pkgver=2.5.1.r5775.g42a9d64
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5775.g42a9d64-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5775.g42a9d64/opencode-git-2.5.1.r5775.g42a9d64-1-x86_64.pkg.tar.zst")
sha256sums=('c75511cae22561fdb7000669e8e888baf1cb845fb07ceb15b14cfc9d037a348f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5775.g42a9d64-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
