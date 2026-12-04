# Maintainer: buckket <felix@buckket.org>

_pkgname=gotify-server
pkgname=${_pkgname}-bin
pkgver=3.2.0
pkgrel=1
pkgdesc='A simple server for sending and receiving messages'
arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url='https://github.com/gotify/server'
depends=('glibc')
license=('MIT')
provides=('gotify-server')
conflicts=('gotify-server')
backup=('etc/gotify/server.env')
install=gotify-server.install
source=("https://raw.githubusercontent.com/gotify/server/v${pkgver}/gotify-server.env.example"
        'config.patch'
        'tmpfiles.conf'
        'sysusers.conf'
        'gotify-server.service')

declare -xA _arches
_arches['x86_64']=amd64
_arches['i686']=386
_arches['armv7h']=arm-7
_arches['aarch64']=arm64

# Add sources for the supported architectures.
for key in "${!_arches[@]}"
do
  declare -n source_x="source_${key}"
  source_x=("gotify-linux-${_arches[$key]}-${pkgver}.zip::$url/releases/download/v${pkgver}/gotify-linux-${_arches[$key]}.zip")
done

sha256sums=('60f410c89caacd6edd8429d74abcae22b1d8cd33ad60735c836512a7e6278dce'
            'a5348cf2dbf74552ff334bd138b24e7d24cd3bfea7fb1f8c3ef9ca9a3f0903c8'
            '9f2740e770ebf5b894370df3529ed7d244ff71d549088b24dd73eaa343b24ecf'
            '150a84f2f89d70c147cc3a2dbddb469f262ed2e8b6d3ffcb74eccb49dfdb2a24'
            '2f4b11daa1c7f3be0ad4a6fdcc01ffbda6e918539bfe10bb4dc90ea97f1d6723')
sha256sums_x86_64=('fc2d43dd405df179df2b1d2dd1295a020777987193c3f4b368fc49db6452cda2')
sha256sums_i686=('98134f0e46914fb34f3fb173a8ca8d780c652bcfb3b4e387a38350fa4d39f822')
sha256sums_armv7h=('ad431279d4f48b57986707a04ffc3c8b38dbeeaa1bf5e0441aee285641ad60df')
sha256sums_aarch64=('953b76241fc1a8994eedb03418de5cd840683b7316a891e42d71651419263ad0')

prepare() {
  patch --follow-symlinks --forward -o "$srcdir/server.env" gotify-server.env.example config.patch
}

# The _arches associative array is not visible inside package(). I don't know
# why. If someone does, please post a solution in the comments.
_exe_name=gotify-linux-${_arches[$CARCH]}
package() {
  install -Dm755 "${_exe_name}" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/server.env" "$pkgdir/etc/gotify/server.env"
  install -Dm644 gotify-server.service "$pkgdir/usr/lib/systemd/system/$_pkgname.service"
  install -Dm644 tmpfiles.conf "$pkgdir/usr/lib/tmpfiles.d/$_pkgname.conf"
  install -Dm644 sysusers.conf "$pkgdir/usr/lib/sysusers.d/$_pkgname.conf"
}
