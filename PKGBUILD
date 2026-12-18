pkgname=opencode-git-bin
pkgver=2.6.3.r239.gb77cbd8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r239.gb77cbd8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r238.g1a56f8a/opencode-git-2.6.3.r239.gb77cbd8-1-x86_64.pkg.tar.zst")
sha256sums=('d81088b8b64cf94c253e29dae55e58d336e617eae3ab0fbf608ceb459cd92a4b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r239.gb77cbd8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
