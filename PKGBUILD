pkgname=opencode-git-bin
pkgver=2.5.1.r5556.g5b98f6f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5556.g5b98f6f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5556.g5b98f6f/opencode-git-2.5.1.r5556.g5b98f6f-1-x86_64.pkg.tar.zst")
sha256sums=('c926d9dcfec6966e06df52b4c0e446b0223f3df6f0882e754a2dca5393fa5b76')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5556.g5b98f6f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
