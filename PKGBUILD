# Maintainer: Guru <anjanaya@gmail.com>
pkgname=tetheron-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Connect an Android phone to the Linux desktop over your own network (Phone Link for Linux)"
arch=('x86_64')
url="https://github.com/tetheron/tetheron"
license=('GPL-3.0-or-later' 'MPL-2.0')
depends=('gtk4' 'libadwaita' 'avahi' 'android-tools' 'pipewire' 'pipewire-audio' 'wireplumber'
         'bluez' 'gstreamer' 'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad' 'gst-libav'
         'glib2' 'libunwind' 'hicolor-icon-theme')
optdepends=('v4l2loopback-dkms: phone as webcam'
            'polkit: virtual camera set-up from the app'
            'ufw: firewall application profile')
provides=('tetheron')
conflicts=('tetheron' 'tether')
options=('!strip' '!debug')
install=tetheron-bin.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/tetheron/tetheron/releases/download/v${pkgver}/tether-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('1805d220982db9e56f8ea85a896582418204f782e6d40687dc9fbf59032e1374')

package() {
    cd "tether-${pkgver}-linux-x86_64"

    install -Dm755 -t "${pkgdir}/usr/bin" bin/tether bin/tetherd bin/tether-cli
    install -Dm755 libexec/tether/tether-webcam-setup "${pkgdir}/usr/libexec/tether/tether-webcam-setup"

    install -Dm644 lib/systemd/user/tetherd.service "${pkgdir}/usr/lib/systemd/user/tetherd.service"
    install -Dm644 share/dbus-1/services/org.tether.Daemon.service "${pkgdir}/usr/share/dbus-1/services/org.tether.Daemon.service"
    install -Dm644 share/polkit-1/actions/org.tether.webcam-setup.policy "${pkgdir}/usr/share/polkit-1/actions/org.tether.webcam-setup.policy"
    install -Dm644 share/applications/org.tether.Tether.desktop "${pkgdir}/usr/share/applications/org.tether.Tether.desktop"
    install -Dm644 share/icons/hicolor/scalable/apps/org.tether.Tether.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/org.tether.Tether.svg"
    install -Dm644 share/metainfo/org.tether.Tether.metainfo.xml "${pkgdir}/usr/share/metainfo/org.tether.Tether.metainfo.xml"
    install -Dm644 ufw/tether "${pkgdir}/etc/ufw/applications.d/tether"

    install -Dm644 -t "${pkgdir}/usr/share/doc/tether/wireplumber" share/doc/tether/wireplumber/*
    install -Dm644 README.md "${pkgdir}/usr/share/doc/tether/README.md"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" share/doc/tether/LICENSE share/doc/tether/NOTICE
}
