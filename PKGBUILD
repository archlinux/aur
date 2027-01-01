pkgname=opencode-git-bin
pkgver=2.7.0.r299.g486ea72
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r299.g486ea72-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r299.g486ea72/opencode-git-2.7.0.r299.g486ea72-1-x86_64.pkg.tar.zst")
sha256sums=('568cb00440d483d4b46c10e711a71925fec4df1e71b9984e14259bbf0d74d6da')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r299.g486ea72-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
