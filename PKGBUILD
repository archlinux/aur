pkgname=opencode-git-bin
pkgver=2.5.1.r5653.gb2053ba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5656.g74be889-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5653.gb2053ba/opencode-git-2.5.1.r5656.g74be889-1-x86_64.pkg.tar.zst")
sha256sums=('b07c1758e8303af9c5642ab9299a8f32d90a5fc897be83a9aea524afe127f6fb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5656.g74be889-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
