pkgname=opencode-git-bin
pkgver=2.6.3.r168.ge13b218
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r168.ge13b218-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r168.ge13b218/opencode-git-2.6.3.r168.ge13b218-1-x86_64.pkg.tar.zst")
sha256sums=('54fb7f0f78390c4f7d2e8ba5c202523620295b57c0fb2a7b782f4373c50ec9fc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r168.ge13b218-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
