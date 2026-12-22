pkgname=opencode-git-bin
pkgver=2.6.6.r695.g0e46b9d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r695.g0e46b9d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r695.g0e46b9d/opencode-git-2.6.6.r695.g0e46b9d-1-x86_64.pkg.tar.zst")
sha256sums=('429dbd5c44b82170eab7d24bf8ed78a80ea060f1b7a7791a3e0a30a9d37b0a46')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r695.g0e46b9d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
