# Maintainer: AmetistYT <ametist0yt@gmail.com>
pkgname=soundpaaad-bin
pkgver=0.3.0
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
sha256sums=('10aa6c3f3907bb35214e7253378cc743ebc00b996b4e8db71aa6d0f4c861b6aa'
            'a7b1a7b99bf58b1307e42ed72169c093c159ca9db9caaf138975054d0b364dda'
            'ad87bc2a2b6f9e97793b43816f6c9a5f2fa3c035d8025e4994dd7033ddcdc66a')

package() {
    install -Dm755 "soundpaad-${pkgver}" "${pkgdir}/usr/bin/soundpaad"
    install -Dm644 "com.soundpaad.app.desktop" "${pkgdir}/usr/share/applications/com.soundpaad.app.desktop"
    install -Dm644 "com.soundpaad.app.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.soundpaad.app.svg"
}
