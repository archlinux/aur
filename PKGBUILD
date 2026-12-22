pkgname=opencode-git-bin
pkgver=2.6.7.r106.g3faab84
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r106.g3faab84-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r106.g3faab84/opencode-git-2.6.7.r106.g3faab84-1-x86_64.pkg.tar.zst")
sha256sums=('6da5e3ffe6cdd1ff4b1c9b460c134c63a3f8b699b89725834f9d65d12f2066c2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r106.g3faab84-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
