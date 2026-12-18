pkgname=opencode-git-bin
pkgver=2.6.3.r222.gaf8d17d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r222.gaf8d17d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r222.gaf8d17d/opencode-git-2.6.3.r222.gaf8d17d-1-x86_64.pkg.tar.zst")
sha256sums=('b5382009300553ce9bdc59a3d75c1c09e3c099d9fd119ea1f11aeae464e664c6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r222.gaf8d17d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
