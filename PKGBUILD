pkgname=opencode-git-bin
pkgver=2.7.0.r140.g2b73fbe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r140.g2b73fbe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r140.g2b73fbe/opencode-git-2.7.0.r140.g2b73fbe-1-x86_64.pkg.tar.zst")
sha256sums=('9b0e8b38c2af9d5f5bc6509b32f6dd2e123da31bd7f0858ee8fbc1477eb83522')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r140.g2b73fbe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
