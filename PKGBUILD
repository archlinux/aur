pkgname=opencode-git-bin
pkgver=2.6.4.r231.g883884f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r231.g883884f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r231.g883884f/opencode-git-2.6.4.r231.g883884f-1-x86_64.pkg.tar.zst")
sha256sums=('0c68b40ea685b5f3a2c01db77a8a7500ffdc59ab30069a62561de832e04e90dc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r231.g883884f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
