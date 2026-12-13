pkgname=opencode-git-bin
pkgver=2.5.1.r5423.gb89c7e1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5423.gb89c7e1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5423.gb89c7e1/opencode-git-2.5.1.r5423.gb89c7e1-1-x86_64.pkg.tar.zst")
sha256sums=('348a700a0e54e71088eabfd41782e00f7f209fb03807f8e44d5ff81d9eff5744')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5423.gb89c7e1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
