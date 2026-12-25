pkgname=opencode-git-bin
pkgver=2.6.7.r408.ge825251
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r408.ge825251-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r408.ge825251/opencode-git-2.6.7.r408.ge825251-1-x86_64.pkg.tar.zst")
sha256sums=('fa4924acc2ed8636665bcf6d3c7988deca10f477baeef8868d74f1df35aae935')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r408.ge825251-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
