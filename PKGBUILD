pkgname=opencode-git-bin
pkgver=2.7.0.r219.g8c8b669
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r219.g8c8b669-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r219.g8c8b669/opencode-git-2.7.0.r219.g8c8b669-1-x86_64.pkg.tar.zst")
sha256sums=('c454ec3e6001cd85018031f129cfaefa205c9641efcd685a89053c16d44b9a75')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r219.g8c8b669-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
