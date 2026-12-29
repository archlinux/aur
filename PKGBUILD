pkgname=opencode-git-bin
pkgver=2.7.0.r42.g4e3782f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r42.g4e3782f/opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst")
sha256sums=('749f99549a1bb059e8b009a6c5aede5b6b11d1139d4865614c9ed187c6171df3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r42.g4e3782f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
