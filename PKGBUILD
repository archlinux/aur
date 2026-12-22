pkgname=opencode-git-bin
pkgver=2.6.7.r221.g8e3d88a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r221.g8e3d88a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r221.g8e3d88a/opencode-git-2.6.7.r221.g8e3d88a-1-x86_64.pkg.tar.zst")
sha256sums=('96820e0131f6eb66b089bc06dd4eb379c1c8bcc29c15f08c21291227cba43b51')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r221.g8e3d88a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
