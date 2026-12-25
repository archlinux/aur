pkgname=opencode-git-bin
pkgver=2.6.7.r405.g990ce89
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r405.g990ce89-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r405.g990ce89/opencode-git-2.6.7.r405.g990ce89-1-x86_64.pkg.tar.zst")
sha256sums=('333003f6bfbafb4420a911f60040ce32dcea69fcbd82fb6a971bb442275006db')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r405.g990ce89-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
