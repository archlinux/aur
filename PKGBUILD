pkgname=opencode-git-bin
pkgver=2.6.6.r106.g5c8e6a2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r106.g5c8e6a2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r106.g5c8e6a2/opencode-git-2.6.6.r106.g5c8e6a2-1-x86_64.pkg.tar.zst")
sha256sums=('80acb977b388811dcc97f2f06f3de94d0866169660258c6a88f466b8f44f9000')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r106.g5c8e6a2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
