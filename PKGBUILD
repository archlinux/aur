pkgname=opencode-git-bin
pkgver=2.7.0.r154.gd41affe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r154.gd41affe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r154.gd41affe/opencode-git-2.7.0.r154.gd41affe-1-x86_64.pkg.tar.zst")
sha256sums=('5413cfe81b234572541799362287229605aad42efc49d04782648a2abbd7553b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r154.gd41affe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
