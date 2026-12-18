pkgname=opencode-git-bin
pkgver=2.6.4.r199.gea1d0b1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r199.gea1d0b1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r199.gea1d0b1/opencode-git-2.6.4.r199.gea1d0b1-1-x86_64.pkg.tar.zst")
sha256sums=('c30cf9934aa7f28c1f6f2f5c61b995d09bae91995ca57694a2313caeb2b35e3f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r199.gea1d0b1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
