pkgname=opencode-git-bin
pkgver=2.7.0.r316.gc7b38b4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r316.gc7b38b4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r316.gc7b38b4/opencode-git-2.7.0.r316.gc7b38b4-1-x86_64.pkg.tar.zst")
sha256sums=('89d6750f949a6a8eb508ed55b3eba19cfb6d7e9f766fe0a6d52b8ad83d7d01d0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r316.gc7b38b4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
