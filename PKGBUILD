pkgname=opencode-git-bin
pkgver=2.6.7.r658.ge904f08
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r658.ge904f08-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r658.ge904f08/opencode-git-2.6.7.r658.ge904f08-1-x86_64.pkg.tar.zst")
sha256sums=('baf1cb7ea0038ac9ac6380f5494ccddcac5964789b2c2546774187da481cbe7f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r658.ge904f08-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
