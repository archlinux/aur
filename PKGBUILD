pkgname=opencode-git-bin
pkgver=2.6.7.r433.gb91ac48
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r433.gb91ac48-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r433.gb91ac48/opencode-git-2.6.7.r433.gb91ac48-1-x86_64.pkg.tar.zst")
sha256sums=('3a223685c1683a271972d7eb28f61b3e9a13c968363f001fda4d85c87ff80914')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r433.gb91ac48-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
