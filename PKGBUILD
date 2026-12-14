pkgname=opencode-git-bin
pkgver=2.5.1.r5518.ge0c2f5b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5519.g1d33f70-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5518.ge0c2f5b/opencode-git-2.5.1.r5519.g1d33f70-1-x86_64.pkg.tar.zst")
sha256sums=('83168eeed61800a63d9b544a55f682e490f3bc350c231b33d2b0fbdaeeebff4b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5519.g1d33f70-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
