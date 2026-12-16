pkgname=opencode-git-bin
pkgver=2.5.1.r5910.gd9b8a6e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5910.gd9b8a6e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5910.gd9b8a6e/opencode-git-2.5.1.r5910.gd9b8a6e-1-x86_64.pkg.tar.zst")
sha256sums=('1970ab699bd0d619981a80b6da3242c3e60851aa86c6e04252871a006b070150')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5910.gd9b8a6e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
