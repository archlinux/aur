pkgname=opencode-git-bin
pkgver=2.5.1.r5451.g246406a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5451.g246406a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5451.g246406a/opencode-git-2.5.1.r5451.g246406a-1-x86_64.pkg.tar.zst")
sha256sums=('b13bbfff6ccaf34945e3dd9e5333c2cde561193f0446b2335b92a7f58fc6fe08')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5451.g246406a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
