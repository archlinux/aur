# Maintainer: platun0v <me@platun0v.ru>
# Contributor: archsal <account@salvanwezel.be>
pkgname=statlocker-companion
pkgver=1.2.10
pkgrel=1
# Earlier releases were versioned by date (20261110), which sorts above 1.x.
epoch=1
pkgdesc='Native Linux companion app for Statlocker and Deadlock'
arch=('x86_64')
url='https://statlocker.gg/deadlock-companion-app'
license=('unknown')
depends=('fuse2')
options=('!strip')
# Latest version: https://updates.statlocker.gg/companion/latest.json
source=(
  "${pkgname}-${pkgver}.AppImage::https://updates.statlocker.gg/companion/${pkgver}/statlocker-companion_${pkgver}_amd64.AppImage"
  'statlocker-companion'
  'statlocker-companion.desktop'
)
sha256sums=('d9ed639d9dcb39793716a185536007b1abee661dc18ddf9d7bb78fbb8985b251'
            '5291ee2cfd48631089ee436d142257db1387720e696e1d2abe5a5278b88256f6'
            '4dbb9c53f625570f1d2efcd5cb5286a8e71b7ce15cb8c5fef9f1438c1da7bc52')

prepare() {
  chmod +x "${pkgname}-${pkgver}.AppImage"
  "./${pkgname}-${pkgver}.AppImage" --appimage-extract 'usr/share/icons/*' >/dev/null
}

package() {
  install -Dm755 "${pkgname}-${pkgver}.AppImage" \
    "$pkgdir/usr/lib/$pkgname/$pkgname.AppImage"
  install -Dm755 statlocker-companion "$pkgdir/usr/bin/statlocker-companion"
  install -Dm644 statlocker-companion.desktop \
    "$pkgdir/usr/share/applications/statlocker-companion.desktop"
  for icon in squashfs-root/usr/share/icons/hicolor/*/apps/statlocker-companion.png; do
    install -Dm644 "$icon" "$pkgdir/${icon#squashfs-root/}"
  done
}
