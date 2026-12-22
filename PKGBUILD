pkgname=opencode-git-bin
pkgver=2.6.7.r184.g98dc362
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r184.g98dc362-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r184.g98dc362/opencode-git-2.6.7.r184.g98dc362-1-x86_64.pkg.tar.zst")
sha256sums=('b257ca0e5cfd4a35cdd5c5dc537a34a84f6aeeb29a4ac1bb138c483fc203a690')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r184.g98dc362-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
