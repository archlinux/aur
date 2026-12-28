pkgname=opencode-git-bin
pkgver=2.6.7.r596.gaad4021
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r596.gaad4021-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r596.gaad4021/opencode-git-2.6.7.r596.gaad4021-1-x86_64.pkg.tar.zst")
sha256sums=('5b14c5489cf692a67476ac331a4dd333ed8607144b68922bcdc9f2712168157b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r596.gaad4021-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
