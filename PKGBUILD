pkgname=opencode-git-bin
pkgver=2.6.7.r264.ged4b700
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r264.ged4b700-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r264.ged4b700/opencode-git-2.6.7.r264.ged4b700-1-x86_64.pkg.tar.zst")
sha256sums=('4c38fd7a544c18d9cd1c82cfd45f87f071ed4370bb08a7e9a37053c458f281ae')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r264.ged4b700-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
