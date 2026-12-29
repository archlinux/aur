pkgname=opencode-git-bin
pkgver=2.6.7.r655.g169de47
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r655.g169de47-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r655.g169de47/opencode-git-2.6.7.r655.g169de47-1-x86_64.pkg.tar.zst")
sha256sums=('8a4e69aa5dd346b6bb4a8bbd6965de2397c70578e51aa37956d4a0f72628348c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r655.g169de47-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
