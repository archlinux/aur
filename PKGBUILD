pkgname=opencode-git-bin
pkgver=2.5.1.r5876.gffa795c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5877.g29d0ef7920-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5876.gffa795c/opencode-git-2.5.1.r5877.g29d0ef7920-1-x86_64.pkg.tar.zst")
sha256sums=('4a9b5460e2c5738c3cff461249b34e8172a095bcad17c0e8846e20032a20d6a1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5877.g29d0ef7920-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
