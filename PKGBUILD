pkgname=opencode-git-bin
pkgver=2.6.4.r320.g765f4b5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r320.g765f4b5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r320.g765f4b5/opencode-git-2.6.4.r320.g765f4b5-1-x86_64.pkg.tar.zst")
sha256sums=('3d03d2a05d0d95e65dfb7bed4f2a4c1f694752b9f570ceedbf8af61677ee8612')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r320.g765f4b5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
