pkgname=opencode-git-bin
pkgver=2.6.6.r301.g04f9ac6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r301.g04f9ac6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r301.g04f9ac6/opencode-git-2.6.6.r301.g04f9ac6-1-x86_64.pkg.tar.zst")
sha256sums=('a251b0f333803dae90da3ce5aee6b691036861570d202aeede53feed9557d0d7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r301.g04f9ac6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
