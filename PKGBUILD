pkgname=opencode-git-bin
pkgver=2.6.5.r61.g42b31a9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.5.r61.g42b31a9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.5.r61.g42b31a9/opencode-git-2.6.5.r61.g42b31a9-1-x86_64.pkg.tar.zst")
sha256sums=('a2a3afcab6955f05c61082d646d8aa17bd1bcd49ffc074ee2f659d7602938838')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.5.r61.g42b31a9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
