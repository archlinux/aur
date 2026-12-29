pkgname=opencode-git-bin
pkgver=2.7.0.r20.gb3f7f16
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r20.gb3f7f16-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r20.gb3f7f16/opencode-git-2.7.0.r20.gb3f7f16-1-x86_64.pkg.tar.zst")
sha256sums=('e2dfca9acc5b1628363da2b53d9739c0ce7b5f90c246e7ab3d551b5ab311c03b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r20.gb3f7f16-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
