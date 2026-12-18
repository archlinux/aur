pkgname=opencode-git-bin
pkgver=2.6.4.r93.g2d27705
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r93.g2d27705-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r93.g2d27705/opencode-git-2.6.4.r93.g2d27705-1-x86_64.pkg.tar.zst")
sha256sums=('591ff6ee2f15051dd2382e808d6b1fb6be2025bb483b488ca3b814c7a28e9436')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r93.g2d27705-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
