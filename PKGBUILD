pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4689.gd2ba160
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4689.gd2ba160-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4689.gd2ba160/opencode-rune-git-0.0.0.dev.r4689.gd2ba160-1-x86_64.pkg.tar.zst")
sha256sums=('caaf9905492de5ce001c90f7251437d51c9f6b537a74fb61295119c594b50af8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4689.gd2ba160-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
