pkgname=opencode-git-bin
pkgver=2.5.1.r5629.g6cc3362
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5629.g6cc3362-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5629.g6cc3362/opencode-git-2.5.1.r5629.g6cc3362-1-x86_64.pkg.tar.zst")
sha256sums=('3c133dc3dbc2123ab5a0c90bcf1030f6494094b6685349c5daaf97f6c3bb0b96')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5629.g6cc3362-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
