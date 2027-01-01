pkgname=opencode-git-bin
pkgver=2.7.0.r304.g9e070f8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r304.g9e070f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r304.g9e070f8/opencode-git-2.7.0.r304.g9e070f8-1-x86_64.pkg.tar.zst")
sha256sums=('58a03659a1cdba34a3e6eb37da1a531eecf0b4b815a17b80beefb662da9d3279')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r304.g9e070f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
