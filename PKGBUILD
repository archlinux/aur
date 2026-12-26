pkgname=opencode-git-bin
pkgver=2.6.7.r454.ga01b34a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r454.ga01b34a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r454.ga01b34a/opencode-git-2.6.7.r454.ga01b34a-1-x86_64.pkg.tar.zst")
sha256sums=('ad9b1c2043a0d5a4d41f5b67f6fe5038293275f724e032e887762981efacceb5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r454.ga01b34a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
