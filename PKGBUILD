pkgname=opencode-git-bin
pkgver=2.6.4.r429.g2c035fd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r429.g2c035fd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r429.g2c035fd/opencode-git-2.6.4.r429.g2c035fd-1-x86_64.pkg.tar.zst")
sha256sums=('c8bd559397ef453d102e30d18bfda9874a16192aec16c19d1467bde1c7704473')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r429.g2c035fd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
