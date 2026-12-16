pkgname=opencode-git-bin
pkgver=2.5.1.r5903.gdb8904b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5903.gdb8904b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5903.gdb8904b/opencode-git-2.5.1.r5903.gdb8904b-1-x86_64.pkg.tar.zst")
sha256sums=('9a37e8b693482967b85618225590625ed244370d16bda828bd4803f55de3e217')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5903.gdb8904b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
