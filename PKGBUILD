pkgname=opencode-git-bin
pkgver=2.7.0.r199.g8610528
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r199.g8610528-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r199.g8610528/opencode-git-2.7.0.r199.g8610528-1-x86_64.pkg.tar.zst")
sha256sums=('5fbe9d01f1e62f9f4691497da6316ea0cfa7b0be0fbcecf4b8ee2a46f14ad418')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r199.g8610528-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
