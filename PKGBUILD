pkgname=opencode-git-bin
pkgver=2.6.7.r389.g68c4a66
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r389.g68c4a66-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r389.g68c4a66/opencode-git-2.6.7.r389.g68c4a66-1-x86_64.pkg.tar.zst")
sha256sums=('2c8e7d4884a8a5bf84ac624463a710e0fbdabf3b72ce931db663ff132dcb8d38')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r389.g68c4a66-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
