pkgname=opencode-git-bin
pkgver=2.6.7.r625.g00e342e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r625.g00e342e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r625.g00e342e/opencode-git-2.6.7.r625.g00e342e-1-x86_64.pkg.tar.zst")
sha256sums=('c6423379c9d3100b32399c8f9b6202646367c5e35ab3962e9773c728bf7d1874')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r625.g00e342e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
