# Maintainer: ThunderAss maintainers <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=thunderass-bin
pkgver=161.0
pkgrel=2
pkgdesc='Thunderbird-based mail client with a native Linux tray and login autostart'
arch=('x86_64')
url='https://github.com/TheAssFoundation/ThunderAss'
license=('MPL-2.0')
depends=('glibc' 'gcc-libs' 'gtk3' 'dbus' 'alsa-lib' 'libpulse' 'libx11' 'libxt'
         'fontconfig' 'hicolor-icon-theme')
provides=("thunderass=$pkgver")
conflicts=('thunderass')
options=('!strip' '!debug')
_tag="v${pkgver}-${pkgrel}"
_raw="https://raw.githubusercontent.com/TheAssFoundation/ThunderAss/$_tag"
source=("$url/releases/download/$_tag/thunderass-${pkgver}-${pkgrel}-linux-x86_64.tar.xz"
        "$_raw/packaging/thunderass"
        "$_raw/packaging/thunderass.desktop"
        "$_raw/packaging/policies.json"
        "thunderass.svg::$_raw/mail/branding/nightly/content/about-logo.svg"
        "thunderass-symbolic.svg::$_raw/mail/branding/nightly/TB-symbolic.svg")
sha256sums=('0c5c3a02c5baa78a24ff5f418e333fcb721dfca4a5a193c085af1c73964b7e15'
            'f96c59c7b5402caae51823e3d5021b162aec859889064cad42ed2c172d5d825a'
            '52d67c45d56e48f1685e13b69140853356866be5ab6aa3d3a8e18948bae81d31'
            'e977c3d690224dd727d8761d2c0a66ba41bfd02ae0fd7850c4545d06b5a8e63c'
            'b51cb9c12ab1e6a7aceab54115aeda534e5556231f7a9640a63505e7e3991b63'
            '3af2ab2a5fb2b79239109023cf1179b935d1cbd9568a82614b5f297504d6cf57')

package() {
    install -d "$pkgdir/usr/lib"
    cp -a thunderbird "$pkgdir/usr/lib/thunderass"
    install -Dm755 thunderass "$pkgdir/usr/bin/thunderass"
    install -Dm644 thunderass.desktop "$pkgdir/usr/share/applications/thunderass.desktop"
    install -Dm644 policies.json "$pkgdir/usr/lib/thunderass/distribution/policies.json"
    local size
    for size in 16 22 24 32 48 64 128 256; do
        install -Dm644 "thunderbird/chrome/icons/default/default$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/thunderass.png"
    done
    install -Dm644 thunderass.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/thunderass.svg"
    install -Dm644 thunderass-symbolic.svg \
        "$pkgdir/usr/share/icons/hicolor/symbolic/apps/thunderass-symbolic.svg"
}
