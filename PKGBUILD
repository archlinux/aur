pkgname=opencode-git-bin
pkgver=2.6.7.r278.g4abc488
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r278.g4abc488-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r278.g4abc488/opencode-git-2.6.7.r278.g4abc488-1-x86_64.pkg.tar.zst")
sha256sums=('78853a6f11298dad8b4eb40190dc8fc3ebd76b3cef8ab70a79aad812fd881340')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r278.g4abc488-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
