pkgname=opencode-git-bin
pkgver=2.5.1.r5772.gf4821c9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5772.gf4821c9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5772.gf4821c9/opencode-git-2.5.1.r5772.gf4821c9-1-x86_64.pkg.tar.zst")
sha256sums=('55ab97147f310403658a97b690ef98b092c453bf30e8ec2177ada9b5fc9ff6a4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5772.gf4821c9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
