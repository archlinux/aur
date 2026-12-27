pkgname=opencode-git-bin
pkgver=2.6.7.r555.g54fe816
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r555.g54fe816-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r555.g54fe816/opencode-git-2.6.7.r555.g54fe816-1-x86_64.pkg.tar.zst")
sha256sums=('e781383f50eae811732be937c2e421f25532d11760fc53f6f4d6b91b7e495b0f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r555.g54fe816-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
