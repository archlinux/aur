pkgname=opencode-git-bin
pkgver=2.6.7.r451.g5e185d6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r451.g5e185d6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r451.g5e185d6/opencode-git-2.6.7.r451.g5e185d6-1-x86_64.pkg.tar.zst")
sha256sums=('562216d984ddd2d3222af9e364fd6cdf838c29b4c9003999d4bd87b0068dda97')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r451.g5e185d6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
