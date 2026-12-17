pkgname=opencode-git-bin
pkgver=2.5.1.r5963.g2efd5ee
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5963.g2efd5ee-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5963.g2efd5ee/opencode-git-2.5.1.r5963.g2efd5ee-1-x86_64.pkg.tar.zst")
sha256sums=('b04c63fdd2f959fe7dd3b4335d4bf0207f00f02b458ebaaf43d44588932f9820')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5963.g2efd5ee-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
