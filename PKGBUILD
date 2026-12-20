pkgname=opencode-git-bin
pkgver=2.6.6.r138.g2c2ee81
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r138.g2c2ee81-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r138.g2c2ee81/opencode-git-2.6.6.r138.g2c2ee81-1-x86_64.pkg.tar.zst")
sha256sums=('39c3883441dc361ee9fc3efb96130ca618700d40260fb48d03c88cdae04572a8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r138.g2c2ee81-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
