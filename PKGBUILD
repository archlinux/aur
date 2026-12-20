pkgname=opencode-git-bin
pkgver=2.6.6.r114.g23180e9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r114.g23180e9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r114.g23180e9/opencode-git-2.6.6.r114.g23180e9-1-x86_64.pkg.tar.zst")
sha256sums=('a027e8eb2b8d84fa63f12401d3c43355bde064514aac0b89d87e297e9b336e31')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r114.g23180e9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
