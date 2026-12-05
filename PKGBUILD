# Maintainer: WoWo-kun <imamyabunaiya13@gmail.com>
pkgname=aj199-max-carbon-fiber-linux
pkgver=0.1.1
pkgrel=1
pkgdesc="GTK4 configurator for the AJAZZ AJ199 Max Carbon Fiber mouse"
arch=('any')
url="https://github.com/xcvbn13/aj199-max-carbon-fiber-linux"
license=('MIT')
depends=('python' 'python-gobject' 'gtk4')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d295ba1f937ea4935df3e650f8c46f0d014fd665b861e8a78ade47984b99ae0c')

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 packaging/bin/ajazz-max "$pkgdir/usr/bin/ajazz-max"
    install -Dm755 packaging/bin/ajazz-max-cli "$pkgdir/usr/bin/ajazz-max-cli"
    install -Dm644 ajazz.py "$pkgdir/usr/lib/ajazz-max/ajazz.py"
    install -Dm644 ajazz_gui.py "$pkgdir/usr/lib/ajazz-max/ajazz_gui.py"
    install -Dm644 mouse.png "$pkgdir/usr/lib/ajazz-max/mouse.png"
    install -Dm644 99-ajazz.rules "$pkgdir/usr/lib/udev/rules.d/99-ajazz.rules"
    install -Dm644 packaging/ajazz-max.desktop \
        "$pkgdir/usr/share/applications/ajazz-max.desktop"
    install -Dm644 packaging/icons/ajazz-max.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/ajazz-max.png"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
