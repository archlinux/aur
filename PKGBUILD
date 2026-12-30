pkgname=gcad-bin
pkgver=0.10.0
pkgrel=1
pkgdesc='Parametric CAD written like G-code: one operation per line'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/gcad'
license=('GPL-3.0-or-later')
depends=(glibc gcc-libs)
provides=('gcad')
conflicts=('gcad')
options=('!debug')
_asset=gcad-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/gcad/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/gcad/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f8bd756636d5578241171061e42089f4a0fb4f4e55dabb3540a6d63db1cbde23')
sha256sums_aarch64=('7772e9c8a7e73068d71d5099fd380c4494f127049f98b5c62b2d0ab23b46f9ba')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 gcad "$pkgdir/usr/bin/gcad"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/gcad-bin/LICENSE"
    install -Dm644 gcad.desktop "$pkgdir/usr/share/applications/gcad.desktop"
    install -Dm644 gcad.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/gcad.png"
    install -Dm644 README.md "$pkgdir/usr/share/doc/gcad/README.md"
    install -Dm644 docs/format.md "$pkgdir/usr/share/doc/gcad/format.md"
}
