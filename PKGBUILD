pkgname=opencode-git-bin
pkgver=2.5.1.r5512.gb32ca1e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5512.gb32ca1e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5512.gb32ca1e/opencode-git-2.5.1.r5512.gb32ca1e-1-x86_64.pkg.tar.zst")
sha256sums=('8c156a6f27bc02d6b081904688204bc0327ab0e1c073d96b94ff262f02c6f065')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5512.gb32ca1e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
