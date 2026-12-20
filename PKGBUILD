pkgname=opencode-git-bin
pkgver=2.6.4.r460.gfa43a3d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r460.gfa43a3d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r460.gfa43a3d/opencode-git-2.6.4.r460.gfa43a3d-1-x86_64.pkg.tar.zst")
sha256sums=('43237f7aa42f6e8cd30434e0257589f30b246aa646a9c430f4d0e655ea7ec559')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r460.gfa43a3d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
