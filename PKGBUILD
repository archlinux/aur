pkgname=opencode-git-bin
pkgver=2.6.7.r343.g156ec7b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r343.g156ec7b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r343.g156ec7b/opencode-git-2.6.7.r343.g156ec7b-1-x86_64.pkg.tar.zst")
sha256sums=('d601be2e64ac84f8e566719718bb2ccc3a4698d5c5011d23fdd81fbc04db8609')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r343.g156ec7b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
