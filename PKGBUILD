pkgname=opencode-git-bin
pkgver=2.5.1.r5479.g746e8f3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5480.gb47a5cd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5479.g746e8f3/opencode-git-2.5.1.r5480.gb47a5cd-1-x86_64.pkg.tar.zst")
sha256sums=('9dac6efa4319b3c482912fea2c1ae62ebbc8e27b0fc4275d3ffad64380e90029')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5480.gb47a5cd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
