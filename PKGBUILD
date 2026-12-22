pkgname=opencode-git-bin
pkgver=2.6.6.r594.gc297eb7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r594.gc297eb7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r594.gc297eb7/opencode-git-2.6.6.r594.gc297eb7-1-x86_64.pkg.tar.zst")
sha256sums=('de39aa8547d6a3d23ed569eab94591580e3ef5737a02cb5305122e9a55e5d74d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r594.gc297eb7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
