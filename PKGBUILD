pkgname=opencode-git-bin
pkgver=2.7.0.r222.g9b6c85f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r222.g9b6c85f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r222.g9b6c85f/opencode-git-2.7.0.r222.g9b6c85f-1-x86_64.pkg.tar.zst")
sha256sums=('e98629f3d63e22351232544055df098c7c6f1a6a8e3202c3ad8291bdd02f32ed')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r222.g9b6c85f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
