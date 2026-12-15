pkgname=opencode-git-bin
pkgver=2.5.1.r5638.g216c0dd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5638.g216c0dd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5638.g216c0dd/opencode-git-2.5.1.r5638.g216c0dd-1-x86_64.pkg.tar.zst")
sha256sums=('83fecf93b1ab8acf6daed6aedc5db0569a134108e333e450db99a0367aad83b7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5638.g216c0dd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
