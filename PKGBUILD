pkgname=opencode-git-bin
pkgver=2.6.3.r286.gf964637
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r286.gf964637-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r286.gf964637/opencode-git-2.6.3.r286.gf964637-1-x86_64.pkg.tar.zst")
sha256sums=('a438076cf1ddaafcfc6d5ae000a07cb03550ea2d7de30b59b2f079fe698c39a3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r286.gf964637-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
