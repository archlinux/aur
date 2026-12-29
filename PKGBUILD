pkgname=opencode-git-bin
pkgver=2.6.7.r689.g73a69a1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r689.g73a69a1/opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst")
sha256sums=('d9fddf3571f0374bacbfa0ff9221c5644900a8fff1afa23f137f23d9ffeec586')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
