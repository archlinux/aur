pkgname=opencode-git-bin
pkgver=2.5.1.r5509.g1c4e4f8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5510.gc4e4f47-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5509.g1c4e4f8/opencode-git-2.5.1.r5510.gc4e4f47-1-x86_64.pkg.tar.zst")
sha256sums=('3840d7a050d66c363858c8bb6a705daeb2ae5697f7ec92155c1558237e3b52b2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5510.gc4e4f47-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
