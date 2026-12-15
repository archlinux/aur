pkgname=opencode-git-bin
pkgver=2.5.1.r5664.g1308642
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5665.g50d035e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5664.g1308642/opencode-git-2.5.1.r5665.g50d035e-1-x86_64.pkg.tar.zst")
sha256sums=('26a9daa76deb62fff54d5be4235761c9bcae8a0b658f3d5bae7ec6261832f953')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5665.g50d035e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
