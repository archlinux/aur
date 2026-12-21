pkgname=opencode-git-bin
pkgver=2.6.6.r311.gadd950e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r311.gadd950e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r311.gadd950e/opencode-git-2.6.6.r311.gadd950e-1-x86_64.pkg.tar.zst")
sha256sums=('527e99d52c0549cfdac7b96f7f2504c13a42885e59cfb720393f4700d5360399')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r311.gadd950e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
