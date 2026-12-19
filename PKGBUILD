pkgname=opencode-git-bin
pkgver=2.6.4.r419.g9500b03
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r419.g9500b03-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r419.g9500b03/opencode-git-2.6.4.r419.g9500b03-1-x86_64.pkg.tar.zst")
sha256sums=('f08757f9cf2177aa3026009e83e23d2c36f474a65e6a46768ea071fa0748df2a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r419.g9500b03-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
