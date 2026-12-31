pkgname=opencode-git-bin
pkgver=2.7.0.r176.ga3e3b9a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r176.ga3e3b9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r176.ga3e3b9a/opencode-git-2.7.0.r176.ga3e3b9a-1-x86_64.pkg.tar.zst")
sha256sums=('31ef092d51a041bb5a216c2a42944bd793498367d79321b9780302cbc2e0f267')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r176.ga3e3b9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
