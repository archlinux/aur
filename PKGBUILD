pkgname=opencode-git-bin
pkgver=2.6.6.r468.ga45a840
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r468.ga45a840-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r468.ga45a840/opencode-git-2.6.6.r468.ga45a840-1-x86_64.pkg.tar.zst")
sha256sums=('07c8807f18ea541920752623dbdcb630371072f04c72112de9c1d7fc5a260cd1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r468.ga45a840-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
