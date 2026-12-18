pkgname=opencode-git-bin
pkgver=2.6.3.r200.gb593c6b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r201.g36863c6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r200.gb593c6b/opencode-git-2.6.3.r201.g36863c6-1-x86_64.pkg.tar.zst")
sha256sums=('fb3b31ebfa032d143af16651a42df9f1f347a83706c709ff9e86f5fdd2b23cb8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r201.g36863c6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
