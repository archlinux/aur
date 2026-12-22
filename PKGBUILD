pkgname=opencode-git-bin
pkgver=2.6.7.r168.g46db28b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r168.g46db28b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r168.g46db28b/opencode-git-2.6.7.r168.g46db28b-1-x86_64.pkg.tar.zst")
sha256sums=('815171b4ff25e053e2194ba513593cefe279effa070ca1e5bf7adeddf4297a62')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r168.g46db28b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
