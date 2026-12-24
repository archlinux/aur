pkgname=opencode-git-bin
pkgver=2.6.7.r351.g6bd5651
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r351.g6bd5651-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r351.g6bd5651/opencode-git-2.6.7.r351.g6bd5651-1-x86_64.pkg.tar.zst")
sha256sums=('8f92f0d8a9f02fec0e3daf830322450c21d9bb1b5d4da315b5c9361b3f0d65ba')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r351.g6bd5651-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
