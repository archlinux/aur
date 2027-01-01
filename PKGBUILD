pkgname=opencode-git-bin
pkgver=2.7.0.r276.g473cf45
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r276.g473cf45-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r276.g473cf45/opencode-git-2.7.0.r276.g473cf45-1-x86_64.pkg.tar.zst")
sha256sums=('99b983e82a76afe1e9ac9c2088ae09231a315e1b24b8cae83db687fc365a0065')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r276.g473cf45-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
