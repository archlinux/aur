pkgname=opencode-git-bin
pkgver=2.5.1.r5630.g2fec7f3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5630.g2fec7f3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5630.g2fec7f3/opencode-git-2.5.1.r5630.g2fec7f3-1-x86_64.pkg.tar.zst")
sha256sums=('fb068fc521348fddadffa7c699f33b29e0ca0410060458a0954d5e5e6fbe2c27')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5630.g2fec7f3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
