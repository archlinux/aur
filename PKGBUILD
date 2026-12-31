pkgname=opencode-git-bin
pkgver=2.7.0.r175.gc7d6d0e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r175.gc7d6d0e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r175.gc7d6d0e/opencode-git-2.7.0.r175.gc7d6d0e-1-x86_64.pkg.tar.zst")
sha256sums=('d17e819b4cf8e415012e34b05c2b41f12540506a970332788fa96aa6298688e6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r175.gc7d6d0e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
