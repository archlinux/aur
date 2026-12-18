pkgname=opencode-git-bin
pkgver=2.6.4.r187.g334a44b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r187.g334a44b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r187.g334a44b/opencode-git-2.6.4.r187.g334a44b-1-x86_64.pkg.tar.zst")
sha256sums=('b7ee69f91beb775fc093e059fd392c8bac3adbf7f0b622134874f5d4937d82d0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r187.g334a44b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
