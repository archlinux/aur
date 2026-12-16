pkgname=opencode-git-bin
pkgver=2.5.1.r5835.g35ef896
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5835.g35ef896/opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst")
sha256sums=('2f09b2bbfc0c7e1919bd947be3f05e515538353926ea22c559498b8e8ed3a0c2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
