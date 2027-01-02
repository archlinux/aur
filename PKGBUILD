pkgname=opencode-git-bin
pkgver=2.7.0.r370.g47172f6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r370.g47172f6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r370.g47172f6/opencode-git-2.7.0.r370.g47172f6-1-x86_64.pkg.tar.zst")
sha256sums=('bd6f7f45a02e6e3515c5561736d028b20064c9b970f80549306755816e9cca6c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r370.g47172f6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
