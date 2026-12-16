pkgname=opencode-git-bin
pkgver=2.5.1.r5762.g78ca355
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5762.g78ca355-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5762.g78ca355/opencode-git-2.5.1.r5762.g78ca355-1-x86_64.pkg.tar.zst")
sha256sums=('20f7cb6e543c355a191e30bb834844a7f067d61e1ce642bdf8acfa08fdfe3573')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5762.g78ca355-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
