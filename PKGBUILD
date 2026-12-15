pkgname=opencode-git-bin
pkgver=2.5.1.r5611.gc7a2088
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5611.gc7a2088-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5611.gc7a2088/opencode-git-2.5.1.r5611.gc7a2088-1-x86_64.pkg.tar.zst")
sha256sums=('154904b701d9a37230b149b370d0273ab3f7220fbdbf78dd78461536004c0c7a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5611.gc7a2088-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
