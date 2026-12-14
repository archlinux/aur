pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4986.g54f0a68
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4986.g54f0a68-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4986.g54f0a68/opencode-desktop-git-0.0.0.dev.r4986.g54f0a68-1-x86_64.pkg.tar.zst")
sha256sums=('77ed5be19c8dbac91c89bda07d656638846a21b9dba3675563117894e9d01f9f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4986.g54f0a68-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
