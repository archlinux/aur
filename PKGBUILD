pkgname=opencode-git-bin
pkgver=2.6.1.r34.g1e5768a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r34.g1e5768a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r34.g1e5768a/opencode-git-2.6.1.r34.g1e5768a-1-x86_64.pkg.tar.zst")
sha256sums=('cb0d8c5c8c6fa07b68e07b2cdcb82e93f0a3f0914935c2ba912d5f2a0b4683c6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r34.g1e5768a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
