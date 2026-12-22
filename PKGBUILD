pkgname=opencode-git-bin
pkgver=2.6.6.r699.ga426a4e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r699.ga426a4e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r699.ga426a4e/opencode-git-2.6.6.r699.ga426a4e-1-x86_64.pkg.tar.zst")
sha256sums=('a0e51881e23b30fc07809afe14e18d864cda936b46000ec072b4da6ee5cd0a89')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r699.ga426a4e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
