pkgname=opencode-git-bin
pkgver=2.5.1.r5532.gcafafca
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5532.gcafafca-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5532.gcafafca/opencode-git-2.5.1.r5532.gcafafca-1-x86_64.pkg.tar.zst")
sha256sums=('014b553ec82d6a88d34dec20ba22f1d8eba1f2c204b899c8e99af30092538e0c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5532.gcafafca-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
