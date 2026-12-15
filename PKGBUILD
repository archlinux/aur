pkgname=opencode-git-bin
pkgver=2.5.1.r5684.gf07f2ea
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5686.gdfc3285-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5684.gf07f2ea/opencode-git-2.5.1.r5686.gdfc3285-1-x86_64.pkg.tar.zst")
sha256sums=('1e67f2b7ba7e0e4b41e275328c5681014042c135490e1c26fe7721886e60cd60')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5686.gdfc3285-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
