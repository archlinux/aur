# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-omarchy
pkgver=1.2.2
pkgrel=1
pkgdesc='Audio mixer and open-audioctl device controls for the Omarchy bar'
arch=('any')
url='https://github.com/open-audioctl/ui-omarchy'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl>=1.2.2' 'quickshell' 'pipewire' 'wireplumber' 'libpulse'
         'bash' 'coreutils' 'util-linux' 'jq' 'dbus' 'systemd')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/ui-omarchy/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('fd7bc4b7c13578b3b62f3df0bb6444a90922159d81001b3a43c5c2667c47cf0d')

check() {
  cd "$srcdir/$pkgname-$pkgver"
  jq -e --arg version "$pkgver" '
    .schemaVersion == 1 and .id == "io.github.open-audioctl.omarchy"
    and .version == $version and .entryPoints.barWidget == "BarWidget.qml"
  ' manifest.json >/dev/null
  test -s BarWidget.qml
  bash -n "bin/$pkgname"
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  local dest="$pkgdir/usr/share/$pkgname"
  install -Dm644 -t "$dest" manifest.json ./*.qml ./*.js
  install -Dm755 "bin/$pkgname" "$dest/bin/$pkgname"
  install -Dm755 "bin/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
