pkgname=opencode-git-bin
pkgver=2.6.6.r91.g525d80a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r91.g525d80a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r91.g525d80a/opencode-git-2.6.6.r91.g525d80a-1-x86_64.pkg.tar.zst")
sha256sums=('9d914ad62988ad22c2f7df70eab272e8f1e67e7adba8b49273b388697f64ff45')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r91.g525d80a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
