pkgname=opencode-git-bin
pkgver=2.6.7.r523.ge80e6c1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r523.ge80e6c1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r523.ge80e6c1/opencode-git-2.6.7.r523.ge80e6c1-1-x86_64.pkg.tar.zst")
sha256sums=('5f2ae4a6b7bf611352ab12c56adc943d98ba718b3f9abfa371235f5bc8aed634')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r523.ge80e6c1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
