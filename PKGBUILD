pkgname=opencode-git-bin
pkgver=2.6.3.r209.g7c06d6c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r209.g7c06d6c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r209.g7c06d6c/opencode-git-2.6.3.r209.g7c06d6c-1-x86_64.pkg.tar.zst")
sha256sums=('f480228a199c4d12f3678401fc0659f885b34cba382e6bb12120c85b05ebbb2e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r209.g7c06d6c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
