pkgname=opencode-git-bin
pkgver=2.5.1.r5792.g4370435
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5792.g4370435-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5792.g4370435/opencode-git-2.5.1.r5792.g4370435-1-x86_64.pkg.tar.zst")
sha256sums=('51a3a56935cfdf5494a2266027326828c7f928e2b86dd7d8c92b7c4cf0872fab')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5792.g4370435-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
