pkgname=opencode-git-bin
pkgver=2.6.7.r280.g0ba8cb0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r280.g0ba8cb0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r280.g0ba8cb0/opencode-git-2.6.7.r280.g0ba8cb0-1-x86_64.pkg.tar.zst")
sha256sums=('cab2a25e057e479aa9627e954031d8ec14c324b052ab900aeefc68d7b00c1cbf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r280.g0ba8cb0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
