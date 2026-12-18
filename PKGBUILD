pkgname=opencode-git-bin
pkgver=2.6.4.r81.gacd3edb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r81.gacd3edb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r81.gacd3edb/opencode-git-2.6.4.r81.gacd3edb-1-x86_64.pkg.tar.zst")
sha256sums=('453d1128147f70710ac6bce59ce7a93c33b0b6173ab74efc4d8bc9c70f1bd1da')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r81.gacd3edb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
