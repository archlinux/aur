pkgname=opencode-git-bin
pkgver=2.6.7.r681.g95bd945
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r681.g95bd945-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r681.g95bd945/opencode-git-2.6.7.r681.g95bd945-1-x86_64.pkg.tar.zst")
sha256sums=('7f8508a7d4d6c93bc310a7d113b4b8bfa883819d74443d08fdbc8fa836117876')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r681.g95bd945-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
