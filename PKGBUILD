pkgname=opencode-git-bin
pkgver=2.5.1.r5617.g5e4740a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5617.g5e4740a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5617.g5e4740a/opencode-git-2.5.1.r5617.g5e4740a-1-x86_64.pkg.tar.zst")
sha256sums=('627aefde22fb43bd5d419929ed6eeb22fcb0961757a5aa85911a78c68fccfbef')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5617.g5e4740a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
