pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3886.g0b46dd5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3886.g0b46dd5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3886.g0b46dd5/opencode-rune-git-0.0.0.dev.r3886.g0b46dd5-1-x86_64.pkg.tar.zst")
sha256sums=('3c2aa01abc50ffe819f51b2c6ad10d922d9df039a0c4397bfb356ec2cfb43c10')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3886.g0b46dd5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
