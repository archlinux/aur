pkgname=opencode-git-bin
pkgver=2.6.7.r155.g4df42b6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r155.g4df42b6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r155.g4df42b6/opencode-git-2.6.7.r155.g4df42b6-1-x86_64.pkg.tar.zst")
sha256sums=('9383c152dc12777a84727358b00efd840f6dee7819a6effe398e037de11e5b7e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r155.g4df42b6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
