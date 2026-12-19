pkgname=opencode-git-bin
pkgver=2.6.4.r428.g6d62256
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r428.g6d62256-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r428.g6d62256/opencode-git-2.6.4.r428.g6d62256-1-x86_64.pkg.tar.zst")
sha256sums=('fa5858be468cb016404cd79f5b48f976b25a22208063a4e45390521d99f70f3c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r428.g6d62256-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
