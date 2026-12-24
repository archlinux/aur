pkgname=opencode-git-bin
pkgver=2.6.7.r333.g07c6537
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r333.g07c6537-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r333.g07c6537/opencode-git-2.6.7.r333.g07c6537-1-x86_64.pkg.tar.zst")
sha256sums=('f92a6becfbdf049c08a5a22312bf0052c4b03162c159836e1af891e83ae72609')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r333.g07c6537-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
