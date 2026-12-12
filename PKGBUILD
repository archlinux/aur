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
depends=('alsa-lib' 'alsa-utils' 'glibc' 'systemd')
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
    "${pkgbase}.sysusers"
    "${pkgbase}.tmpfiles"
    "${pkgbase}.user.service"
    'README.md'
    'README.uk.md'
)
sha256sums=(
    'b9bbbff64a19a5b45e34b832bbd69f8aec9982987fdf8e59f8ef69f2ac4e9b1e'
    '2a497584f330df194b69a7faa3c45a820444f86c28fb6bdbd9b40f4737c47dc0'
    '07312e3243366dcfb987a8f21c49fdfef13f427ad60f7139a64fe4253997bf82'
    'cbda8db8c4b6c1ecf497170763438f90a30fe963b90139360f315d0979a7ecfd'
    'b9a3ee306e0d7c082dca00cbe7f9b35d90ccdf3e69fd531bcf446221743e9a86'
    '40a05553adf672de4ed0bebc426876eee67757ae919cdfadd50ad70f4ca40267'
)

prepare() {
    bsdtar -xf data.tar.xz
}

package() {
    cp -a etc usr "$pkgdir/"
    printf '%s' 'Тестовий регіон' > "$pkgdir/usr/share/${pkgbase}/test-region-name"
    install -Dm644 -t "$pkgdir/usr/share/doc/${pkgbase}" README.md README.uk.md
    local service="$pkgdir/usr/lib/systemd/system/${pkgbase}.service"
    install -Dm644 "lib/systemd/system/${pkgbase}.service" "$service"
    sed -i '/^\[Unit\]$/a ConditionFileNotEmpty=/etc/ukrainealarm-client/.regions' "$service"
    install -Dm644 "${pkgbase}.user.service" "$pkgdir/usr/lib/systemd/user/${pkgbase}.service"
    install -Dm644 "${pkgbase}.sysusers" "$pkgdir/usr/lib/sysusers.d/${pkgbase}.conf"
    install -Dm644 "${pkgbase}.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/${pkgbase}.conf"
}
