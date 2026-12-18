pkgname=opencode-git-bin
pkgver=2.6.3.r62.g9a32f4b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r62.g9a32f4b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r62.g9a32f4b/opencode-git-2.6.3.r62.g9a32f4b-1-x86_64.pkg.tar.zst")
sha256sums=('9b02cedd30f3588fd1e0436307593d86731707184103e9d13a0f4738536540a9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r62.g9a32f4b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
