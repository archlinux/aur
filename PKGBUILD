pkgname=opencode-git-bin
pkgver=2.6.7.r598.gf06bcfd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r598.gf06bcfd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r598.gf06bcfd/opencode-git-2.6.7.r598.gf06bcfd-1-x86_64.pkg.tar.zst")
sha256sums=('6cca694af5a8935f6654ad04d9c281c22d8c5e719b129e34a2ca2c2367fe89ff')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r598.gf06bcfd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
