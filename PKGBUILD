pkgname=opencode-git-bin
pkgver=2.5.1.r5636.g531bf40
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5636.g531bf40-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5636.g531bf40/opencode-git-2.5.1.r5636.g531bf40-1-x86_64.pkg.tar.zst")
sha256sums=('9f17cd640e8f8ed51b3088943d9f273e91293e66f1e67fe497c4c756c541e06b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5636.g531bf40-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
