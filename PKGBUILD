pkgname=opencode-git-bin
pkgver=2.7.0.r185.g3c42300
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r185.g3c42300-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r185.g3c42300/opencode-git-2.7.0.r185.g3c42300-1-x86_64.pkg.tar.zst")
sha256sums=('dec6e2599a28ecabf7efb4852c87735dcdc46081fa8ab3a69b7c922b8128e36e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r185.g3c42300-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
