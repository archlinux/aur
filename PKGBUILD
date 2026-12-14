pkgname=opencode-git-bin
pkgver=2.5.1.r5476.g5bf2886
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5476.g5bf2886-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5476.g5bf2886/opencode-git-2.5.1.r5476.g5bf2886-1-x86_64.pkg.tar.zst")
sha256sums=('d236b74812405b72bb5d300005a7f270680e2cf58d578144d0e10c7fac31fe68')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5476.g5bf2886-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
