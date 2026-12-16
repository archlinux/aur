pkgname=opencode-git-bin
pkgver=2.5.1.r5782.g35db9eb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5782.g35db9eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5782.g35db9eb/opencode-git-2.5.1.r5782.g35db9eb-1-x86_64.pkg.tar.zst")
sha256sums=('f8a104e3c437b0299070c879b0fba8f025a92483eb4331868c2e581562f4e32f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5782.g35db9eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
