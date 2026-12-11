pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4704.ge1450ea
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4704.ge1450ea-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4704.ge1450ea/opencode-rune-git-0.0.0.dev.r4704.ge1450ea-1-x86_64.pkg.tar.zst")
sha256sums=('92cf62391dedd33f35520821b508177d186e5b8819c3144221a2da5588264702')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4704.ge1450ea-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
