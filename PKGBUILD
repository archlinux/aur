pkgname=opencode-git-bin
pkgver=2.6.6.r62.gfb64f79
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r62.gfb64f79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r62.gfb64f79/opencode-git-2.6.6.r62.gfb64f79-1-x86_64.pkg.tar.zst")
sha256sums=('d8a0643d1d0d73bb73f71f2925915ce5f167ea175d7cd44620c00e133a8ae801')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r62.gfb64f79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
