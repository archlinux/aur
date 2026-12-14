pkgname=opencode-git-bin
pkgver=2.5.1.r5474.g01f3672
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5474.g01f3672/opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst")
sha256sums=('0cfa7e409b01eae77d390182154b5137a536cd4eaf774b5258475198038abef1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5475.g6eb263b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
