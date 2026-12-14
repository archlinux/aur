pkgname=opencode-git-bin
pkgver=2.5.1.r5460.gedeab26
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5461.g3bd0a5f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5460.gedeab26/opencode-git-2.5.1.r5461.g3bd0a5f-1-x86_64.pkg.tar.zst")
sha256sums=('c94d554c8c6e13bd8729a85f6bbf6bce86ad1d2301027e98f0a2895cb02dcddd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5461.g3bd0a5f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
