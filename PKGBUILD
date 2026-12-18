pkgname=opencode-git-bin
pkgver=2.6.3.r78.gdbcbf8d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r78.gdbcbf8d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r78.gdbcbf8d/opencode-git-2.6.3.r78.gdbcbf8d-1-x86_64.pkg.tar.zst")
sha256sums=('6e5f591dd6310d184b5daeed6fb3f5806f28be8d3cc8760d706536c2c2265e6f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r78.gdbcbf8d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
