pkgname=opencode-git-bin
pkgver=2.6.7.r638.g0092314
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r638.g0092314-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r638.g0092314/opencode-git-2.6.7.r638.g0092314-1-x86_64.pkg.tar.zst")
sha256sums=('9bd5df9c19589cbc6d1a3b35e354cb94e7a73e6d7ef0d3d9c005faf9497fc0a3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r638.g0092314-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
