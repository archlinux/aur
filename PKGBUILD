pkgname=opencode-git-bin
pkgver=2.6.7.r217.g1d609a2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r217.g1d609a2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r217.g1d609a2/opencode-git-2.6.7.r217.g1d609a2-1-x86_64.pkg.tar.zst")
sha256sums=('ae625c24fabfdd5cb660988ad0cd5671556530b830887f61c94944856c51eb82')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r217.g1d609a2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
