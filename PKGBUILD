pkgname=opencode-git-bin
pkgver=2.6.7.r666.g2d366e8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r666.g2d366e8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r666.g2d366e8/opencode-git-2.6.7.r666.g2d366e8-1-x86_64.pkg.tar.zst")
sha256sums=('6c7a788c8a5b594c049844f9c07e48a7a824e3c0c4d3826128e5171807f91f54')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r666.g2d366e8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
