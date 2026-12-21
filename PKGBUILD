pkgname=opencode-git-bin
pkgver=2.6.6.r420.g4670e14
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r420.g4670e14-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r420.g4670e14/opencode-git-2.6.6.r420.g4670e14-1-x86_64.pkg.tar.zst")
sha256sums=('a8e49baa0eaaea2ca2b09cc2d623f79d52bff4eda67a1630ea55689a962f64d1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r420.g4670e14-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
