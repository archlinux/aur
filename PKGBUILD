pkgname=opencode-git-bin
pkgver=2.6.7.r315.g37ffa33
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r315.g37ffa33-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r315.g37ffa33/opencode-git-2.6.7.r315.g37ffa33-1-x86_64.pkg.tar.zst")
sha256sums=('1d09628055c6c13028fefee5bd1a4eb2af908ef07265ea9870310a477b98b04e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r315.g37ffa33-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
