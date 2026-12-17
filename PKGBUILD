pkgname=opencode-git-bin
pkgver=2.6.1.r58.g44179f5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r58.g44179f5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r58.g44179f5/opencode-git-2.6.1.r58.g44179f5-1-x86_64.pkg.tar.zst")
sha256sums=('582860e5700c11c1bc93cc3a25f932e0925774ccfe5717f9f21683534d156b37')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r58.g44179f5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
