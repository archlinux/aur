# Maintainer: Escape0707 <tothesong at gmail dot com>
# Contributor: Loewetiger <loewetiger at tuta dot io>

pkgname=obs-pipewire-audio-capture-bin
pkgver=1.2.2
pkgrel=1
pkgdesc='Audio device and application capture for OBS Studio using PipeWire'
arch=('x86_64')
url='https://github.com/dimtpap/obs-pipewire-audio-capture'
license=('GPL-2.0-only')
depends=('obs-studio>=33' 'wireplumber')
optdepends=('pipewire-pulse: record PulseAudio applications'
            'pipewire-jack: record JACK applications'
            'pipewire-alsa: record ALSA applications')
provides=('obs-pipewire-audio-capture')
conflicts=('obs-pipewire-audio-capture')
source=($pkgname-$pkgver-33.tar.gz::$url/releases/download/$pkgver/linux-pipewire-audio-$pkgver-33.tar.gz)
b2sums=('c95f82c4c7e4ce6d236e12068e0ff55a31ffe20535382d39192fdaf3cb3044fdcb4a6e26e824aa54e8d96be502604024c153dc2a154c85b56f5f1d5308088a85')

package() {
  install -Dm755 "${srcdir}/linux-pipewire-audio/linux-pipewire-audio.so" "${pkgdir}/usr/lib/obs-modules/plugins/linux-pipewire-audio.so"
  install -Dm644 "${srcdir}/linux-pipewire-audio/data/locale/"*.ini -t "${pkgdir}/usr/share/obs/obs-modules/plugins/linux-pipewire-audio/locale/"
}
