pkgname=opencode-git-bin
pkgver=2.5.1.r5897.g5860168
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5897.g5860168-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5897.g5860168/opencode-git-2.5.1.r5897.g5860168-1-x86_64.pkg.tar.zst")
sha256sums=('dae20da24f12d9915c3bd432a36fe4ce305aec6364193ff3982387675dcc612e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5897.g5860168-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
