# Maintainer: AmetistYT <ametist0yt@gmail.com>
pkgname=soundpaaad-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Soundpad alternative with PipeWire virtual mic & global hotkeys (Rust + Slint)"
arch=('x86_64')
url="https://github.com/ametistik1337/soundpaad"
license=('MIT')
depends=('pipewire-pulse' 'libpulse' 'openssl' 'ttf-material-symbols-variable')
optdepends=('pulseaudio: PulseAudio server (alternative to PipeWire)')
provides=('soundpaad' 'soundpad')
conflicts=('soundpaad' 'soundpad')
source=("soundpaad-${pkgver}::https://github.com/ametistik1337/soundpaad/releases/download/v${pkgver}/soundpaad"
        "com.soundpaad.app.desktop"
        "com.soundpaad.app.svg")
sha256sums=('1e9dad1de0daf4e6f19ea9199518b951dc1561bb3e25b2ad871fb4215403cdc4'
            'd10597a2b6a058d1d3dddab03daf1073d8ae6a616ca9f7aed93062430227b09b'
            'ad87bc2a2b6f9e97793b43816f6c9a5f2fa3c035d8025e4994dd7033ddcdc66a')

package() {
    install -Dm755 "soundpaad-${pkgver}" "${pkgdir}/usr/bin/soundpaad"
    install -Dm644 "com.soundpaad.app.desktop" "${pkgdir}/usr/share/applications/com.soundpaad.app.desktop"
    install -Dm644 "com.soundpaad.app.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.soundpaad.app.svg"
}
