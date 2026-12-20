pkgname=opencode-git-bin
pkgver=2.6.4.r453.g2e93272
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r453.g2e93272-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r453.g2e93272/opencode-git-2.6.4.r453.g2e93272-1-x86_64.pkg.tar.zst")
sha256sums=('072be048a7baa66db2e79b7b2608c56ed1f051ed216aa8d0e269f2821c029acf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r453.g2e93272-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
