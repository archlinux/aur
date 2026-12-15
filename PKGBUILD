pkgname=opencode-git-bin
pkgver=2.5.1.r5728.gbf7ecf0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5728.gbf7ecf0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5728.gbf7ecf0/opencode-git-2.5.1.r5728.gbf7ecf0-1-x86_64.pkg.tar.zst")
sha256sums=('88eabb69141b0b9a6252fd7e3d6152b23af671f8f6a0954767b9f1e578f5c7e2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5728.gbf7ecf0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
