pkgname=opencode-git-bin
pkgver=2.7.0.r296.g2b4ea78
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r296.g2b4ea78-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r296.g2b4ea78/opencode-git-2.7.0.r296.g2b4ea78-1-x86_64.pkg.tar.zst")
sha256sums=('b404c84a026c6cd449bec21e7c96746a21fe91c1ecd5abcbbeb52b2cb048dbde')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r296.g2b4ea78-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
