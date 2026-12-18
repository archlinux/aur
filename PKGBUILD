pkgname=opencode-git-bin
pkgver=2.6.4.r114.g10a66bc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r114.g10a66bc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r114.g10a66bc/opencode-git-2.6.4.r114.g10a66bc-1-x86_64.pkg.tar.zst")
sha256sums=('8d0dd4ef481ca6c785ab2a795ea642047b1e81f82b25e5b21e64a54318a8b9e0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r114.g10a66bc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
