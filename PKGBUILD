pkgname=opencode-git-bin
pkgver=2.5.1.r5558.gb083f86
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5558.gb083f86-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5558.gb083f86/opencode-git-2.5.1.r5558.gb083f86-1-x86_64.pkg.tar.zst")
sha256sums=('29acecea4fec01d2494388026a61b266526ca67782c953157762ca7dac4c4f67')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5558.gb083f86-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
