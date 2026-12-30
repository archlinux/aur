pkgname=opencode-git-bin
pkgver=2.7.0.r167.g889ca42
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r167.g889ca42-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r167.g889ca42/opencode-git-2.7.0.r167.g889ca42-1-x86_64.pkg.tar.zst")
sha256sums=('87f5f720293c60063b0f7a0e3b9b6a66df9cea7aaf4dc1159a3cd72323241eab')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r167.g889ca42-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
