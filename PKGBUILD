# Maintainer: Clarence <chemio9@foxmail.com>
pkgname=udev-mojhon-storm2
pkgver=0.1
pkgrel=1
pkgdesc="Udev rules to force Mojhon Storm 2 XInput mode (e2b7:122c) to bind to xpad driver"
arch=('any')
url="https://www.mojhon.cn/product/controller/storm"
license=('0BSD')
depends=('systemd' 'udev')
install="${pkgname}.install"
source=("storm2-xinput.rules")
sha256sums=('0741d7555b306787fefe017c3c92d44f084bb1f517d090a2693c967b10d8c4cc')
b2sums=('8b2f2b7f3538ec3ccb76126fca4fec70b5f2363f8f4384eed3d38d1114a973f38b8a1153bd1dd2e940a36e5b54e40110429797053d90d3ae6676cde29de88eef')

package() {
    install -Dm644 "${srcdir}/storm2-xinput.rules" \
        "${pkgdir}/usr/lib/udev/rules.d/65-storm2-xinput.rules"
}
