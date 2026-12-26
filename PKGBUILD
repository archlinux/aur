pkgname=opencode-git-bin
pkgver=2.6.7.r437.g2ace7df
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r437.g2ace7df-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r437.g2ace7df/opencode-git-2.6.7.r437.g2ace7df-1-x86_64.pkg.tar.zst")
sha256sums=('2573257c6dc5e316bc40b5ed36ed983dd947fd51ef5bd6e399d464663c0f3cfe')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r437.g2ace7df-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
