pkgname=opencode-git-bin
pkgver=2.6.7.r379.gaaf4475
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r379.gaaf4475-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r379.gaaf4475/opencode-git-2.6.7.r379.gaaf4475-1-x86_64.pkg.tar.zst")
sha256sums=('acb35acf18935e4be3e0f15156f4fd623ce3dabba92a2e12f1d383ba8ac28141')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r379.gaaf4475-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
