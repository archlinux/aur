pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4799.ga66c865
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4799.ga66c865-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4799.ga66c865/opencode-rune-git-0.0.0.dev.r4799.ga66c865-1-x86_64.pkg.tar.zst")
sha256sums=('a98ce191f6a5b101333c5f593886a9fd1a05f091cb81f02c5349492ae4fb0a6a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4799.ga66c865-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
