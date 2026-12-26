pkgname=opencode-git-bin
pkgver=2.6.7.r445.g48471e4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r445.g48471e4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r445.g48471e4/opencode-git-2.6.7.r445.g48471e4-1-x86_64.pkg.tar.zst")
sha256sums=('3de6ae6d09b39a3cd5173c91bdcb4669f2c2e0f81859dd6b72bf0b50676eac64')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r445.g48471e4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
