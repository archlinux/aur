pkgname=opencode-git-bin
pkgver=2.7.0.r17.g12b55fa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r17.g12b55fa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r17.g12b55fa/opencode-git-2.7.0.r17.g12b55fa-1-x86_64.pkg.tar.zst")
sha256sums=('cfaf9a1b2f72f40f7d0268b4a09128282143c73e549d76ead2d24853ad90326f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r17.g12b55fa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
