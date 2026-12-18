pkgname=opencode-git-bin
pkgver=2.6.4.r146.gcf19737
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r146.gcf19737-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r146.gcf19737/opencode-git-2.6.4.r146.gcf19737-1-x86_64.pkg.tar.zst")
sha256sums=('10892fe4f193781559655fff3040ea77ba06ca9018f4a6908b4d4b000f88ffea')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r146.gcf19737-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
