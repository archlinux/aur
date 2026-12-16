pkgname=opencode-git-bin
pkgver=2.5.1.r5837.g839093d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5837.g839093d/opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst")
sha256sums=('8aec9e77009bcf027bb8af9288e6d4b28e1d60d2d69bf90d22aeac10da2a6b6f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5837.g839093d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
