pkgname=opencode-git-bin
pkgver=2.6.7.r702.g60a9193
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r702.g60a9193-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r702.g60a9193/opencode-git-2.6.7.r702.g60a9193-1-x86_64.pkg.tar.zst")
sha256sums=('6feda0ef3bd06a68b64cae66d2f9b5dc79387bba01c79e37295c9ecdd8238fdb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r702.g60a9193-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
