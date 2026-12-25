pkgname=opencode-git-bin
pkgver=2.6.7.r373.g16cf4be
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r373.g16cf4be-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r373.g16cf4be/opencode-git-2.6.7.r373.g16cf4be-1-x86_64.pkg.tar.zst")
sha256sums=('0da4d2dc7820e53752ce9d190ced0bf08192657b160a748b1b10a2d6366cda44')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r373.g16cf4be-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
