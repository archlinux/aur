pkgname=opencode-git-bin
pkgver=2.6.7.r80.gc6c3d3c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r80.gc6c3d3c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r80.gc6c3d3c/opencode-git-2.6.7.r80.gc6c3d3c-1-x86_64.pkg.tar.zst")
sha256sums=('d837f8e49bf64e0fa5591e68e1b9c3b448955e6130e28ba84d36ad0211788488')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r80.gc6c3d3c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
