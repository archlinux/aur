pkgname=opencode-git-bin
pkgver=2.6.4.r407.gceec970
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r407.gceec970-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r407.gceec970/opencode-git-2.6.4.r407.gceec970-1-x86_64.pkg.tar.zst")
sha256sums=('b084dd40e1d35c58a8a0d9909a5b7a1ee6d64b9bc0c3daed9a99f0e1f7ee6dff')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r407.gceec970-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
