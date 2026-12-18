pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5519.gce27919
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5519.gce27919-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5519.gce27919/opencode-desktop-git-2.6.3.dev.r5519.gce27919-1-x86_64.pkg.tar.zst")
sha256sums=('6ec91891c321f233d8fd7a7d50e3a09d884b243888ed1583c2183b0f4937768f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5519.gce27919-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
