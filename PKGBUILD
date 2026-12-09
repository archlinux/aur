# Maintainer: lenvora <lenvora@users.noreply.github.com>
pkgname=simplymusic-bin
pkgver=1.0.0
pkgrel=2
pkgdesc="FOSS YouTube Music client for desktop (SimplyMusic fork, prebuilt bundle with bundled JRE and libmpv)"
arch=('x86_64')
url="https://github.com/lenvora/SimplyMusic"
license=('GPL-3.0-only')
provides=('simplymusic')
conflicts=('simplymusic')
depends=('gtk3' 'hicolor-icon-theme' 'mpv')
options=(!strip)
source=("SimplyMusic-${pkgver}-linux-x64.tar.gz::https://github.com/lenvora/SimplyMusic/releases/download/v${pkgver}/SimplyMusic-${pkgver}-linux-x64.tar.gz"
        "simplymusic.desktop"
        "simplymusic.png"
        "LICENSE")
sha256sums=('51c03030dd27264a4922caa1ce424a79be74b5c04062e43c0b44a524ab359826'
            'a069347dd17cb2fe4c310572d75b653aeb4efc591cde26d1b69b95673868f449'
            'fa50b78f711607904b1450114a83a1805cef045bd588515ab535d78fb86dd9b0'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

package() {
    install -d "$pkgdir/opt/simplymusic"
    cp -a "$srcdir/SimplyMusic/." "$pkgdir/opt/simplymusic/"

    install -d "$pkgdir/usr/bin"
    ln -s /opt/simplymusic/bin/SimplyMusic "$pkgdir/usr/bin/simplymusic"

    install -Dm644 "$srcdir/simplymusic.desktop" \
        "$pkgdir/usr/share/applications/simplymusic.desktop"

    install -Dm644 "$srcdir/simplymusic.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/simplymusic.png"

    install -Dm644 "$srcdir/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
