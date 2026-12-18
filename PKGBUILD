pkgname=opencode-git-bin
pkgver=2.6.4.r30.g7312e91
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r30.g7312e91-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r30.g7312e91/opencode-git-2.6.4.r30.g7312e91-1-x86_64.pkg.tar.zst")
sha256sums=('89896baf96f51caba4bb5dc55abd47249e66dfbff6348ade84bfcd2929f6bb0e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r30.g7312e91-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
