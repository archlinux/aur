pkgname=opencode-git-bin
pkgver=2.5.1.r5791.g8db90e8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5791.g8db90e8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5791.g8db90e8/opencode-git-2.5.1.r5791.g8db90e8-1-x86_64.pkg.tar.zst")
sha256sums=('642d307896032d7e8fc6616b576bf24f9bf2326aa49f53df6e4e9a6a35470c4c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5791.g8db90e8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
