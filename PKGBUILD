pkgname=opencode-git-bin
pkgver=2.6.7.r332.ge654298
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r332.ge654298-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r332.ge654298/opencode-git-2.6.7.r332.ge654298-1-x86_64.pkg.tar.zst")
sha256sums=('03c37e150cb1bf4250888c56842a551f2a1ae21fb195002606cd26fb9ccfa4d5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r332.ge654298-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
