# Maintainer: Donald <donaldino7712 at gmail dot com>
# Contributor: Fijxu <fijxu <at> zzls <dot> xyz>

# Thanks to the tetrio-desktop and discord_arch_electron packages!!!

_pkgname=tetrio-desktop
_electron=electron
pkgname=tetrio-desktop-electron
pkgver=11
pkgrel=2
pkgdesc='TETR.IO desktop client, using the system Electron package'
arch=('x86_64')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
license=('custom')
url='https://tetr.io/'
depends=('libxss' $_electron)
makedepends=('asar')
# We use the .deb one because it provides .desktop and icon files, it is more easy to deal with it. ;)
source=(
    "$_pkgname::https://tetr.io/about/desktop/builds/$pkgver/TETR.IO%20Setup.deb"
    "tetrio-launcher.sh"
    "tetrio-desktop.desktop"
    "tetrio-desktop-vsync.desktop"
    "LICENSE") # https://tetr.io/about/terms/
sha256sums=(
    '30d09f2e6ae122e906257554206272b0b45097aa2d822c5c8dbf51a8eda37d14'
    'e36fa282854c1fe3f6ee12a4e53c0a5b410a9cd5289e6f6250b7fcdd3c63cc2b'
    '86bef551ba0a8f868659488edb1e7768bf844264d29fe84615525b759c8f1238'
    '08f47c49a7643a9334fc54e3165d913d1fd2dc2444e431050ac17c0b92a16c74'
    '7551ee514200d99a7ff1728ecbc48f290e2e2123b60bfdfb655e1fa61da92290')

prepare() {
    sed -i "s|@PKGNAME@|${_pkgname}|;s|@ELECTRON@|${_electron}|" tetrio-launcher.sh
    tar -xf data.tar.xz

    asar e opt/TETR.IO/resources/app.asar opt/TETR.IO/resources/app
    rm opt/TETR.IO/resources/app.asar

    sed -i "s|app.commandLine.appendSwitch('--disable-frame-rate-limit');|// app.commandLine.appendSwitch('--disable-frame-rate-limit');|" opt/TETR.IO/resources/app/main.js
    sed -i "s|app.commandLine.appendSwitch('--disable-gpu-vsync');|// app.commandLine.appendSwitch('--disable-gpu-vsync');|" opt/TETR.IO/resources/app/main.js

    asar p opt/TETR.IO/resources/app opt/TETR.IO/resources/app.asar --unpack-dir '**'
    rm -rf opt/TETR.IO/resources/app
}

package() {
    install -d "$pkgdir"/usr/lib/$_pkgname

    cp -r $srcdir/opt/TETR.IO/resources/*  "$pkgdir"/usr/lib/$_pkgname/
    install -d "$pkgdir"/usr/{bin,share/{icons,applications}}
    install -Dm 755 "${srcdir}/tetrio-launcher.sh" "${pkgdir}/usr/bin/${_pkgname}"

    cp -r $srcdir/usr/share/icons/hicolor "$pkgdir"/usr/share/icons/
    install -D -m644 "${srcdir}/tetrio-desktop.desktop" "${pkgdir}/usr/share/applications/tetrio-desktop.desktop"
    install -D -m644 "${srcdir}/tetrio-desktop-vsync.desktop" "${pkgdir}/usr/share/applications/tetrio-desktop-vsync.desktop"

    install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    chmod -R go-w "$pkgdir"
}
