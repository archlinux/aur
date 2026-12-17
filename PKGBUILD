pkgname=opencode-git-bin
pkgver=2.6.1.r37.gd362144
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r37.gd362144-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r37.gd362144/opencode-git-2.6.1.r37.gd362144-1-x86_64.pkg.tar.zst")
sha256sums=('766d74c6d8db07fe405337abd7353d1a139d38c334b4d536898f2dadedb1e4a9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r37.gd362144-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
