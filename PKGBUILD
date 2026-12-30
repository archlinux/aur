pkgname=opencode-git-bin
pkgver=2.7.0.r137.g9a92779
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r137.g9a92779-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r137.g9a92779/opencode-git-2.7.0.r137.g9a92779-1-x86_64.pkg.tar.zst")
sha256sums=('29a12f6dee20588564f9338e49113452bcabd5c23455bbc2847c41c76db26721')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r137.g9a92779-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
