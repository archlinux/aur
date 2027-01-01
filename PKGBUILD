pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7213.g36b2aab
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7213.g36b2aab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7213.g36b2aab/opencode-desktop-git-2.7.0.dev.r7213.g36b2aab-1-x86_64.pkg.tar.zst")
sha256sums=('2642cef63c15a29059ac99bb15ee36de02503a31d2dae9086b7f32eaaf818bcc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7213.g36b2aab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
