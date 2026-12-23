pkgname=opencode-git-bin
pkgver=2.6.7.r231.g82ee0a4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r231.g82ee0a4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r231.g82ee0a4/opencode-git-2.6.7.r231.g82ee0a4-1-x86_64.pkg.tar.zst")
sha256sums=('b52eb5aa6290589fd4dc2a6fe5c595cfbe590c03a1ec9fabee4589764a27b380')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r231.g82ee0a4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
