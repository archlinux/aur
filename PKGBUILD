pkgname=opencode-git-bin
pkgver=2.6.7.r558.g51b58b1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r558.g51b58b1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r558.g51b58b1/opencode-git-2.6.7.r558.g51b58b1-1-x86_64.pkg.tar.zst")
sha256sums=('bb44c4ed753c5397ab2ea85f672a463f1a9759773816f1db2afc3283c685ead1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r558.g51b58b1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
