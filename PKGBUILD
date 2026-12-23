pkgname=opencode-git-bin
pkgver=2.6.7.r292.g3bb12c0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r292.g3bb12c0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r292.g3bb12c0/opencode-git-2.6.7.r292.g3bb12c0-1-x86_64.pkg.tar.zst")
sha256sums=('0485f32b309d4aa4235eb7bcac8dd9a64dad8619890de4e33a153d6206b6a4ff')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r292.g3bb12c0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
