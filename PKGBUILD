pkgname=opencode-git-bin
pkgver=2.7.0.r230.g7a415bf
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r230.g7a415bf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r230.g7a415bf/opencode-git-2.7.0.r230.g7a415bf-1-x86_64.pkg.tar.zst")
sha256sums=('6cf49e05f2ec0bf8d9dfa1089758d3714fa91fa595c8cf01cf04abc82db7c2eb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r230.g7a415bf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
