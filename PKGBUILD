pkgname=opencode-git-bin
pkgver=2.7.0.r157.g8e25eba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r157.g8e25eba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r157.g8e25eba/opencode-git-2.7.0.r157.g8e25eba-1-x86_64.pkg.tar.zst")
sha256sums=('a4a597de89560b72856552f08ffcd25b4f71c33b97330edd200e3cf1b00edece')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r157.g8e25eba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
