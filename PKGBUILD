pkgname=opencode-git-bin
pkgver=2.6.7.r650.g1aa0996
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r650.g1aa0996-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r650.g1aa0996/opencode-git-2.6.7.r650.g1aa0996-1-x86_64.pkg.tar.zst")
sha256sums=('0422c7c9c86d96c12446538a8bb9644b1c5e46e14471b97139df54bd8510af9c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r650.g1aa0996-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
