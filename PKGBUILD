pkgname=opencode-git-bin
pkgver=2.6.4.r412.g1cba60e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r412.g1cba60e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r412.g1cba60e/opencode-git-2.6.4.r412.g1cba60e-1-x86_64.pkg.tar.zst")
sha256sums=('6f0ed21832fdd741bad9369d67c03c040342661a16df0b9604b4e9a24c974917')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r412.g1cba60e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
