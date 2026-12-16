pkgname=opencode-git-bin
pkgver=2.5.1.r5850.gb28cbdd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5850.gb28cbdd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5850.gb28cbdd/opencode-git-2.5.1.r5850.gb28cbdd-1-x86_64.pkg.tar.zst")
sha256sums=('8fbb0561083d927e1b223867595e96fde718392b9268174aac475d39ca7c6842')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5850.gb28cbdd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
