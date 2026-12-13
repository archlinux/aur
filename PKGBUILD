pkgname=opencode-git-bin
pkgver=2.5.1.r5404.g6396465
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5404.g6396465-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5404.g6396465/opencode-git-2.5.1.r5404.g6396465-1-x86_64.pkg.tar.zst")
sha256sums=('f7494e2f5f3fb434052acfcd7cd124ef61733fb095b82d9c83c5f4cd7d33e1d3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5404.g6396465-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
