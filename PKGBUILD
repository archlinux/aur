pkgname=opencode-git-bin
pkgver=2.6.7.r632.g4d76de3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r632.g4d76de3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r632.g4d76de3/opencode-git-2.6.7.r632.g4d76de3-1-x86_64.pkg.tar.zst")
sha256sums=('e45f62b6c614b2ae615bbc61106ca71c264273ea4053998b953112470b34ceeb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r632.g4d76de3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
