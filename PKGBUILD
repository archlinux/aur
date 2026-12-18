pkgname=opencode-git-bin
pkgver=2.6.4.r71.g5ea46b1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r71.g5ea46b1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r71.g5ea46b1/opencode-git-2.6.4.r71.g5ea46b1-1-x86_64.pkg.tar.zst")
sha256sums=('7192162396031d72c0386ef525e168b4fca3d83e5a280b9c73e6778b9929d2df')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r71.g5ea46b1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
