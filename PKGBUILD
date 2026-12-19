pkgname=opencode-git-bin
pkgver=2.6.4.r396.g22c4dcc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r396.g22c4dcc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r396.g22c4dcc/opencode-git-2.6.4.r396.g22c4dcc-1-x86_64.pkg.tar.zst")
sha256sums=('7d17c3e84ed162801973525d7c76d64d55a21338963157d6946de837ee81d613')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r396.g22c4dcc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
