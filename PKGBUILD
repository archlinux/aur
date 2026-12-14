pkgname=opencode-git-bin
pkgver=2.5.1.r5540.gf4f490d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5541.g6e77b79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5540.gf4f490d/opencode-git-2.5.1.r5541.g6e77b79-1-x86_64.pkg.tar.zst")
sha256sums=('a3892e6f6589908c7e60a6d89e71f75d11564d9f904d0824599a0382b832fc88')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5541.g6e77b79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
