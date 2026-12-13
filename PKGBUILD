pkgname=opencode-git-bin
pkgver=2.5.1.r5421.g62bb9a3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5421.g62bb9a3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5421.g62bb9a3/opencode-git-2.5.1.r5421.g62bb9a3-1-x86_64.pkg.tar.zst")
sha256sums=('6a872e6ebf58024ea30ff1ea3ab5f473ca44054a993731664f589d7f760327a3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5421.g62bb9a3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
