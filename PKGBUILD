pkgname=opencode-git-bin
pkgver=2.5.1.r5511.g17c865e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5511.g17c865e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5511.g17c865e/opencode-git-2.5.1.r5511.g17c865e-1-x86_64.pkg.tar.zst")
sha256sums=('8f1200bc6e64a7926130ab257ef9518dc91378d625f4be7aba4aec0a0c20d119')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5511.g17c865e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
