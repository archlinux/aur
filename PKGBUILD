pkgname=opencode-git-bin
pkgver=2.6.7.r409.gf6527ba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r409.gf6527ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r409.gf6527ba/opencode-git-2.6.7.r409.gf6527ba-1-x86_64.pkg.tar.zst")
sha256sums=('29d1f0de827eb2c31c71c24adb1c9a4ee5f587a13c088a891faaee7685daa5c6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r409.gf6527ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
