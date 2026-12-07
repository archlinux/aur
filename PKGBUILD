pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3807.gc5aa44f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3807.gc5aa44f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3807.gc5aa44f/opencode-rune-git-0.0.0.dev.r3807.gc5aa44f-1-x86_64.pkg.tar.zst")
sha256sums=('bf7e17888d2386ca7e192a792d7133f902e181b16805c1de688bdef19677b183')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3807.gc5aa44f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
