pkgname=opencode-git-bin
pkgver=2.5.1.r5505.g5d9e035
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5505.g5d9e035-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5505.g5d9e035/opencode-git-2.5.1.r5505.g5d9e035-1-x86_64.pkg.tar.zst")
sha256sums=('9761f92420f4d6f7e1b387e3b23310623946e288a8c48b33561103cf97b0ddf1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5505.g5d9e035-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
