pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4614.g2b432b3
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4616.ge6fbd98-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4614.g2b432b3/opencode-rune-git-0.0.0.dev.r4616.ge6fbd98-1-x86_64.pkg.tar.zst")
sha256sums=('fc649b5f18d0ec72eb210aad9cdf166ebaf7324376382125eb043d700f0970bb')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4616.ge6fbd98-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
