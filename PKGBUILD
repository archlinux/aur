pkgname=opencode-git-bin
pkgver=2.5.1.r5497.g512f309
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5498.g681f523-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5497.g512f309/opencode-git-2.5.1.r5498.g681f523-1-x86_64.pkg.tar.zst")
sha256sums=('a6003cd2f6530ec5068f2d23a3da1b2cb5b1e36229d43cca61e9014c77fdd6ac')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5498.g681f523-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
