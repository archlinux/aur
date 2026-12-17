pkgname=opencode-git-bin
pkgver=2.5.1.r5973.g99d7f45
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5973.g99d7f45-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5973.g99d7f45/opencode-git-2.5.1.r5973.g99d7f45-1-x86_64.pkg.tar.zst")
sha256sums=('6013164fc66be154204de72e6b7a99f3868d8c18da4cda5dcfa3d99df0969b02')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5973.g99d7f45-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
