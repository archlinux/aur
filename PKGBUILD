pkgname=datacraft
pkgver=0.23.0
pkgrel=1
pkgdesc='Lightweight desktop client for SQL databases'
arch=('x86_64' 'aarch64')
url='https://github.com/javy-fernandez/datacraft'
license=('MIT' 'Apache-2.0')
provides=('datacraft')
conflicts=('datacraft-git' 'datacraft-bin')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://github.com/javy-fernandez/datacraft/releases/download/v$pkgver/DataCraft-$pkgver-linux-arm64.tar.gz")

package() {
  install -Dm755 "$srcdir/DataCraft/datacraft" "$pkgdir/usr/bin/datacraft"
  install -Dm644 "$srcdir/DataCraft/datacraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/datacraft.png"
  install -Dm644 "$srcdir/DataCraft/datacraft.desktop" "$pkgdir/usr/share/applications/datacraft.desktop"
  install -Dm644 "$srcdir/DataCraft/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/DataCraft/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
sha256sums_x86_64=('e0253c34cb200908bffda9fe0a6d7e74a5c19e5301c70eeff8fc2d3f35574f39')
sha256sums_aarch64=('6a279a7c277b1477041d2d6ef60fd3f0f5ab6dc4a9ae804b7d13d7d54c664cd7')
