pkgname=opencode-git-bin
pkgver=2.6.6.r183.g831d794
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r183.g831d794-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r183.g831d794/opencode-git-2.6.6.r183.g831d794-1-x86_64.pkg.tar.zst")
sha256sums=('91eb1e6489afe72b4068d37c5d529e72abbcd5bd2e84ebd1872d7811b4daa97b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r183.g831d794-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
