pkgname=opencode-git-bin
pkgver=2.5.1.r5710.g7e4df8c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5711.g1fab892-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5710.g7e4df8c/opencode-git-2.5.1.r5711.g1fab892-1-x86_64.pkg.tar.zst")
sha256sums=('2d1e43e853db1f5082338ff66a577daccdc82296918235c3890a320ab8d9fc57')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5711.g1fab892-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
