pkgname=opencode-git-bin
pkgver=2.5.1.r5415.g469520f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5415.g469520f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5415.g469520f/opencode-git-2.5.1.r5415.g469520f-1-x86_64.pkg.tar.zst")
sha256sums=('a924ec50b717d85c8afb5d55460ce826f7c8cdd12b6068d0466b3aa347ef1b26')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5415.g469520f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
