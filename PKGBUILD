pkgname=opencode-git-bin
pkgver=2.7.0.r387.g93edc1c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r387.g93edc1c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r387.g93edc1c/opencode-git-2.7.0.r387.g93edc1c-1-x86_64.pkg.tar.zst")
sha256sums=('e0a05c0ee1f09dbf4e1d8c81c0b4c548b0c8f0cbd6f91a6d2e08c3e923feefd7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r387.g93edc1c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
