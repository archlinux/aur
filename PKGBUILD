# Maintainer: VVS <vvs@example.com>

pkgname=pipedash-bin
pkgver=0.16.0
pkgrel=1
pkgdesc="Manage CI/CD pipelines from multiple providers - desktop app"
arch=('x86_64' 'aarch64')
url="https://github.com/hcavarsan/pipedash"
license=('GPL-3.0-only')
depends=('webkit2gtk-4.1' 'gtk3')
provides=('pipedash')
conflicts=('pipedash')
source_x86_64=("https://github.com/hcavarsan/pipedash/releases/download/v${pkgver}/pipedash_${pkgver}_amd64.deb")
source_aarch64=("https://github.com/hcavarsan/pipedash/releases/download/v${pkgver}/pipedash_${pkgver}_arm64.deb")
sha256sums_x86_64=('3b91aa4bf15937114e24a571755a389dadf82aee5e9aac5153e6f7c402e108d8')
sha256sums_aarch64=('69a5b2339e26c64c1fc3679b434e74ee4a462c25c06dc70b42a0cf756135dbee')

build() {
  bsdtar -x -f pipedash_${pkgver}_*.deb
  bsdtar -x -f data.tar.*

  sed -i 's|Exec=pipedash-desktop|Exec=pipedash|' usr/share/applications/pipedash.desktop
  sed -i 's|Icon=pipedash-desktop|Icon=pipedash|' usr/share/applications/pipedash.desktop

  find usr/share/icons -name 'pipedash-desktop.png' | while IFS= read -r f; do
    mv "$f" "${f%pipedash-desktop.png}pipedash.png"
  done
}

package() {
  install -Dm755 usr/bin/pipedash-desktop "$pkgdir/usr/bin/pipedash"
  install -Dm644 usr/share/applications/pipedash.desktop "$pkgdir/usr/share/applications/pipedash.desktop"
  install -Dm755 usr/lib/pipedash/gstreamer-1.0/libgsttauriasset.so "$pkgdir/usr/lib/pipedash/gstreamer-1.0/libgsttauriasset.so"

  for _size in 32x32 128x128 '256x256@2'; do
    _src="usr/share/icons/hicolor/${_size}/apps/pipedash.png"
    [ -f "$_src" ] && install -Dm644 "$_src" "$pkgdir/usr/share/icons/hicolor/${_size}/apps/pipedash.png"
  done
}
