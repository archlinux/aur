pkgname=opencode-git-bin
pkgver=2.7.0.r280.g2d1bd21
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r280.g2d1bd21-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r280.g2d1bd21/opencode-git-2.7.0.r280.g2d1bd21-1-x86_64.pkg.tar.zst")
sha256sums=('30a8ca88f4747a0da20421318a73ba82874f8a4b37c4a8b4709a137ebd5f9c7c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r280.g2d1bd21-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
