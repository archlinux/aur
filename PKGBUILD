# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=anydesk-bin
pkgver=8.1.1
pkgrel=3
pkgdesc="The Fast Remote Desktop Application"
arch=('x86_64' 'aarch64')
url="https://anydesk.com"
license=('LicenseRef-AnyDesk')
depends=('at-spi2-core' 'cairo' 'dbus' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libepoxy' 'libevdev'
         'libgcc' 'libglvnd' 'libstdc++' 'libx11' 'libxcb' 'libxdamage' 'libxext' 'libxfixes' 'libxi' 'libxkbfile'
         'libxrandr' 'libxrender' 'libxtst' 'lsb-release' 'pango' 'polkit' 'systemd-libs' 'wayland' 'zlib')
depends_aarch64=('libxkbcommon')
optdepends=('libpulse: audio support' 'gnome-themes-extra: adwaita theme')
conflicts=('anydesk')
provides=('anydesk')
options=('!strip')
install=anydesk-bin.install
source_x86_64=("https://download.anydesk.com/linux/anydesk-${pkgver}-amd64.tar.gz")
source_aarch64=("https://download.anydesk.com/rpi/anydesk-${pkgver}-arm64.tar.gz")
sha256sums_x86_64=('7d8b9c5ee3464657fdf5a5c92bb3d7b1b455364b68b8bbc2a50fbaee19b112c1')
sha256sums_aarch64=('f6dfb49c3c5c94bf118c230ede31524a5c91890be3a182aaaa00d5ad06a73cdf')

package() {
    # install binary
    install -Dm 755 "${srcdir}/anydesk-${pkgver}/anydesk" "${pkgdir}/usr/bin/anydesk"

    # install desktop entry
    install -Dm 644 "${srcdir}/anydesk-${pkgver}/anydesk.desktop" "${pkgdir}/usr/share/applications/anydesk.desktop"

    # install polkit action
    install -Dm 644 "${srcdir}/anydesk-${pkgver}/polkit-1/com.anydesk.anydesk.policy" "${pkgdir}/usr/share/polkit-1/actions/com.anydesk.anydesk.policy"
    # install icon
    install -Dm 644 "${srcdir}/anydesk-${pkgver}/icons/hicolor/scalable/apps/anydesk.svg" "${pkgdir}/usr/share/pixmaps/anydesk.svg"
    # install license
    install -Dm 644 "${srcdir}/anydesk-${pkgver}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # install systemd service
    install -Dm 644 "${srcdir}/anydesk-${pkgver}/systemd/anydesk.service" "${pkgdir}/usr/lib/systemd/system/anydesk.service"
}
