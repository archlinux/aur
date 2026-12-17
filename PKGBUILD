pkgname=opencode-git-bin
pkgver=2.5.1.r5981.gd37b10c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5981.gd37b10c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5981.gd37b10c/opencode-git-2.5.1.r5981.gd37b10c-1-x86_64.pkg.tar.zst")
sha256sums=('1e744290b20ef28025a069ccadd090218eb06e03fb6827c1798d47550a90bc4d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5981.gd37b10c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
