# Maintainer: Yevhen Hurynovych <support@stfalcon.com>
# Contributor: Alexander Hrinchuk <agrynchuk@gmail.com>

pkgbase='ukrainealarm-client'
pkgname="${pkgbase}-bin"
pkgver=0.2.2
pkgrel=1
pkgdesc="Receive air raid alerts in Ukraine with sound notifications or a custom script"
arch=('x86_64')
url="https://www.ukrainealarm.com/linux-app"
license=('LicenseRef-custom')
depends=('alsa-lib' 'alsa-utils' 'glibc')
optdepends=(
    'pipewire-alsa: play sounds through PipeWire'
    'pulseaudio-alsa: play sounds through PulseAudio'
)
provides=("${pkgbase}=${pkgver}")
conflicts=("${pkgbase}")
backup=('etc/ukrainealarm-client/config.ini')
install=ukrainealarm-client.install
options=('!strip')
source=(
    "https://apt.ukrainealarm.com/pool/main/u/${pkgbase}/${pkgbase}_${pkgver}-0~bullseye0_amd64.deb"
)
sha256sums=(
    'b9bbbff64a19a5b45e34b832bbd69f8aec9982987fdf8e59f8ef69f2ac4e9b1e'
)

prepare() {
    bsdtar -xf data.tar.xz
}

package() {
    cp -a etc usr "$pkgdir/"
    local service="$pkgdir/usr/lib/systemd/system/${pkgbase}.service"
    install -Dm644 "lib/systemd/system/${pkgbase}.service" "$service"
}
