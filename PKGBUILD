pkgname=opencode-git-bin
pkgver=2.6.4.r377.g0ad77e5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r377.g0ad77e5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r377.g0ad77e5/opencode-git-2.6.4.r377.g0ad77e5-1-x86_64.pkg.tar.zst")
sha256sums=('840e9904c54557a8a2174c227f9e59ba8af1f2d17f31a3f32f1965aa5a9c8bd1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r377.g0ad77e5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
