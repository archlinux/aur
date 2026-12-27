pkgname=opencode-git-bin
pkgver=2.6.7.r551.g905dbb4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r551.g905dbb4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r551.g905dbb4/opencode-git-2.6.7.r551.g905dbb4-1-x86_64.pkg.tar.zst")
sha256sums=('78413e57b2ead683a3dbec90194973dbb5c1491a8d6f1421ce66761a3a9e4bd2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r551.g905dbb4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
