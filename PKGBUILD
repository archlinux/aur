pkgname=opencode-git-bin
pkgver=2.6.7.r380.g14f6428
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r380.g14f6428-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r380.g14f6428/opencode-git-2.6.7.r380.g14f6428-1-x86_64.pkg.tar.zst")
sha256sums=('21dc33980c02f0f409dacd25aa0a4127757b183da5d5597e192b85df1d72375f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r380.g14f6428-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
