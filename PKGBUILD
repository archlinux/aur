# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>
#
# The release workflow (.gitea/workflows/release.yml) fills in pkgver and
# b2sums from the tag it builds and pushes this to the AUR. This file is the
# one source of truth: an edit made on the AUR side is overwritten.

pkgname=owlpolkit-bin
_pkgname=owlpolkit
pkgver=0.2.2
pkgrel=1
pkgdesc='Polkit authentication agent for the owl desktop: a layer-shell card whose dot row never shows the password length (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlpolkit'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon polkit)
optdepends=('otf-geist-mono-nerd: the font the design is drawn in')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The prebuilt binary is a release build without debug info; without this
# makepkg splits its symbols into an owlpolkit-bin-debug nobody needs.
options=(!debug)
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('f5f37356a6ed3ccb3e5320995234923bafee5999972d50309e956c85cbd061a8681967fb7fedd63c719dfc660804c871d58ff9893d73a6acc1c83df0398da756')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlpolkit "$pkgdir/usr/bin/owlpolkit"
  install -Dm644 owlpolkit.service "$pkgdir/usr/lib/systemd/user/owlpolkit.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
