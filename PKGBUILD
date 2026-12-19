pkgname=opencode-git-bin
pkgver=2.6.4.r256.gfca395d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r256.gfca395d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r256.gfca395d/opencode-git-2.6.4.r256.gfca395d-1-x86_64.pkg.tar.zst")
sha256sums=('644a581cefc6818e782fd365e43a4de5fe1f753fa35c9fdf29017e475bc3d6b2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r256.gfca395d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
