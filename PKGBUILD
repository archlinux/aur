pkgname=opencode-git-bin
pkgver=2.6.4.r451.g120cbfc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r451.g120cbfc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r451.g120cbfc/opencode-git-2.6.4.r451.g120cbfc-1-x86_64.pkg.tar.zst")
sha256sums=('9720e6a02326ca01fea24f22b9831687da3f8fe512b7632369bd53b6c9b807c1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r451.g120cbfc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
