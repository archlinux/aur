pkgname=opencode-git-bin
pkgver=2.5.1.r5565.g221f2f8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5565.g221f2f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5565.g221f2f8/opencode-git-2.5.1.r5565.g221f2f8-1-x86_64.pkg.tar.zst")
sha256sums=('c136523b03cc4300fdb962e2c44de11e5e661aea2facebd2fbe82a3ed74aa106')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5565.g221f2f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
