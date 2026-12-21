pkgname=opencode-git-bin
pkgver=2.6.6.r260.g378528e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r260.g378528e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r260.g378528e/opencode-git-2.6.6.r260.g378528e-1-x86_64.pkg.tar.zst")
sha256sums=('1e264b3b1a9bea8b6c260ce88bd2267445c7a99c88e0e7317662aff5c9a06aca')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r260.g378528e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
