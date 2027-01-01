pkgname=opencode-git-bin
pkgver=2.7.0.r264.g7e834c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r264.g7e834c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r264.g7e834c7/opencode-git-2.7.0.r264.g7e834c7-1-x86_64.pkg.tar.zst")
sha256sums=('a77fc20879c37649cf5971e3153d233365414c694ccc29407a2819d86e8055e8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r264.g7e834c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
