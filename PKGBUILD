pkgname=opencode-git-bin
pkgver=2.6.7.r692.gdd14a17
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r692.gdd14a17/opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst")
sha256sums=('c9161ad635d553aa8b7b32496f1efaec5c166af1081bec9eb2ee53f26b30ebe4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r692.gdd14a17-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
