pkgname=opencode-git-bin
pkgver=2.6.7.r442.gd269e01
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r442.gd269e01-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r442.gd269e01/opencode-git-2.6.7.r442.gd269e01-1-x86_64.pkg.tar.zst")
sha256sums=('11ab036593d0a8f9eef8a919121d1269923c3b41b973eabfaf67e1399ea89d74')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r442.gd269e01-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
