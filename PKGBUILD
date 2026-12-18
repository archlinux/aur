pkgname=opencode-git-bin
pkgver=2.6.4.r59.g48d4a89
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r59.g48d4a89-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r59.g48d4a89/opencode-git-2.6.4.r59.g48d4a89-1-x86_64.pkg.tar.zst")
sha256sums=('79b2f20c8274527445e8086be322139966cc7df72de79f0f1240ba1e60881965')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r59.g48d4a89-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
