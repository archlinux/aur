pkgname=opencode-git-bin
pkgver=2.6.7.r436.g3e8f3b9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r436.g3e8f3b9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r436.g3e8f3b9/opencode-git-2.6.7.r436.g3e8f3b9-1-x86_64.pkg.tar.zst")
sha256sums=('7a52d5c054603a84aeefefd16663e46929160ff5c04ee19d33b2146b7d7ed8e4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r436.g3e8f3b9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
