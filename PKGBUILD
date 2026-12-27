# Maintainer: Vasjan Çupri <vasjancupri04@gmail.com>
pkgname=joy2con-bin
pkgver=0.1.0b2
pkgrel=1
pkgdesc="Switch 2 Joy-Con driver (prebuilt binary daemon/CLI + GNOME app): pairs them over Bluetooth LE and presents them as Switch controllers"
arch=('x86_64' 'aarch64')
url="https://github.com/v4sj4n/joy2con"
license=('GPL-3.0-or-later')
depends=('bluez' 'polkit' 'glibc')
optdepends=(
    'python: GNOME app (JoyCons2)'
    'python-gobject: GNOME app (JoyCons2)'
    'gtk4: GNOME app (JoyCons2)'
    'libadwaita: GNOME app (JoyCons2)'
)
provides=('joy2con')
conflicts=('joy2con')
options=('!strip' '!debug')
install=joy2con.install

source_x86_64=("$url/releases/download/v$pkgver/joy2con-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/joy2con-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('ef3f58aba401a565b42a5d422954ed423a3808bfa4a34c97a2042edce853bd1b')
sha256sums_aarch64=('63e1050d1d1e1f032b3eb00cb8d0327cd509101ac4edd90ab77b4ad76b1badfb')

package() {
    local _dir="joy2con-$pkgver-linux-$CARCH"
    install -d "$pkgdir/opt/$pkgname" "$pkgdir/usr/bin"
    cp -a --no-preserve=ownership "$_dir/joy2con/." "$pkgdir/opt/$pkgname/"
    ln -s "/opt/$pkgname/joy2con" "$pkgdir/usr/bin/joy2con"

    install -Dm644 "$_dir/data/joy2con.service" "$pkgdir/usr/lib/systemd/user/joy2con.service"
    install -Dm644 "$_dir/data/70-joy2con.rules" "$pkgdir/usr/lib/udev/rules.d/70-joy2con.rules"
    install -Dm644 "$_dir/joy2con.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/joy2con.svg"

    install -Dm755 "$_dir/gnome/joycons.py" "$pkgdir/usr/share/joy2con/gnome/joycons.py"
    install -Dm644 "$_dir/gnome/local.joycons.App.desktop" "$pkgdir/usr/share/applications/local.joycons.App.desktop"
    sed -i 's|@DIR@|/usr/share/joy2con/gnome|' "$pkgdir/usr/share/applications/local.joycons.App.desktop"

    install -Dm644 "$_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
