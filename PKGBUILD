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
sha256sums=('e29ac22c7ae6bdf73748d970730744b651b126d91369269699a538648bd4fda4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r154.gd41affe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
