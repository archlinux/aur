# Maintainer: webstriiix <https://github.com/webstriiix>

pkgname=cli-adventure-sheet-bin
_name=cli_adventure_sheet
pkgver=0.13.0
pkgrel=1
pkgdesc='Terminal character sheets for fifth edition games (client for a self-hosted server)'
arch=('x86_64')
url='https://github.com/webstriiix/cli_adventure_sheet'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
optdepends=('vulkan-icd-loader: detailed 3D dice'
            'vulkan-driver: detailed 3D dice')
provides=("cli-adventure-sheet=$pkgver")
conflicts=('cli-adventure-sheet')
options=('!debug')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz")
sha256sums=('9e029d1aebd2952aeb9c08d8e6cf301995474bbde1ad382b336a87b8e72d556e')

package() {
  cd "$_name-$pkgver"
  install -Dm755 cli-adventure-sheet -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE THIRD-PARTY-LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
