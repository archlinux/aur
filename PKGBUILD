pkgname=opencode-git-bin
pkgver=2.5.1.r5695.g8ee343a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5695.g8ee343a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5695.g8ee343a/opencode-git-2.5.1.r5695.g8ee343a-1-x86_64.pkg.tar.zst")
sha256sums=('b6731e5f217e5d59a6d51c247e16cbfeddab680abda3dd881333ecf23185f208')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5695.g8ee343a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
