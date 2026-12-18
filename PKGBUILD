pkgname=opencode-git-bin
pkgver=2.6.4.r229.gad7dcad
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r229.gad7dcad-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r229.gad7dcad/opencode-git-2.6.4.r229.gad7dcad-1-x86_64.pkg.tar.zst")
sha256sums=('d3ada076332a8c6d8968056fcb4e1de23146e21dac3c266d59e2e14a1dcff82a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r229.gad7dcad-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
