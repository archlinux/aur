pkgname=opencode-git-bin
pkgver=2.6.6.r351.gdb1d8bb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r351.gdb1d8bb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r351.gdb1d8bb/opencode-git-2.6.6.r351.gdb1d8bb-1-x86_64.pkg.tar.zst")
sha256sums=('fa73aa078a3cc24f3644e12de778607dcb7cf8d061ec186c3f2ef18d9a3f51d9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r351.gdb1d8bb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
