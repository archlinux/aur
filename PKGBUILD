pkgname=opencode-git-bin
pkgver=2.6.6.r310.g313e864
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r310.g313e864-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r310.g313e864/opencode-git-2.6.6.r310.g313e864-1-x86_64.pkg.tar.zst")
sha256sums=('21eea51ca7a97fd40cbca126787ce038746e480e5ec2567d256c60d5ff6d560f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r310.g313e864-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
