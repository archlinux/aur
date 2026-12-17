pkgname=opencode-git-bin
pkgver=2.5.1.r5939.g50c303f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5939.g50c303f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5939.g50c303f/opencode-git-2.5.1.r5939.g50c303f-1-x86_64.pkg.tar.zst")
sha256sums=('743cdfeae933c0079d2d35db20f737e6d58ab1872b95effa5b8159cdd116d756')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5939.g50c303f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
