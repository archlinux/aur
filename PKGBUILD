pkgname=opencode-git-bin
pkgver=2.6.3.r280.g083c1f9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r280.g083c1f9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r280.g083c1f9/opencode-git-2.6.3.r280.g083c1f9-1-x86_64.pkg.tar.zst")
sha256sums=('2f4ac760ba418cacf9ea83e2775f0f72136d403a3bed45e92f7cf5843403ec6d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r280.g083c1f9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
