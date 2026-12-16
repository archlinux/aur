pkgname=opencode-git-bin
pkgver=2.5.1.r5861.g8ad8a49
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5861.g8ad8a49-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5861.g8ad8a49/opencode-git-2.5.1.r5861.g8ad8a49-1-x86_64.pkg.tar.zst")
sha256sums=('f7cfa725759912a6eb3d5019ac33cfb3058a3de83aa527706b5343dacd874caa')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5861.g8ad8a49-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
