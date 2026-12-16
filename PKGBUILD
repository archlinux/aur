pkgname=opencode-git-bin
pkgver=2.5.1.r5767.ge228b51
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5767.ge228b51-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5767.ge228b51/opencode-git-2.5.1.r5767.ge228b51-1-x86_64.pkg.tar.zst")
sha256sums=('470cafe679fc84ae43173f00397a519099b60ba63436455d270026ff2509df01')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5767.ge228b51-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
