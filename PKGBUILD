pkgname=opencode-git-bin
pkgver=2.6.7.r327.gc16e89b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r327.gc16e89b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r327.gc16e89b/opencode-git-2.6.7.r327.gc16e89b-1-x86_64.pkg.tar.zst")
sha256sums=('5d3080452148468c37038816d29b82565e4c6e0a7a38dc149fd5b574d94b1933')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r327.gc16e89b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
