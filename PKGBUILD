pkgname=opencode-git-bin
pkgver=2.6.7.r190.g9aabd62
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r190.g9aabd62-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r190.g9aabd62/opencode-git-2.6.7.r190.g9aabd62-1-x86_64.pkg.tar.zst")
sha256sums=('1f682a9bc24a73022997a07bcc97946933133dd04132b77336fd6698e0429dac')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r190.g9aabd62-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
