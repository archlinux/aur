# Maintainer: kolin63 <theverylastgoodname at gmail dot com>
pkgname="jds-labs-core"
pkgver="1.5.1"
pkgrel=1
pkgdesc="EQ tool for JDS amps"
arch=('x86_64')
license=('LicenseRef-custom')
url="https://core.jdslabs.com/download-native-app"
options=('!strip')
source=("JDS Labs Core-${pkgver}.AppImage::https://jds-core-releases.nyc3.digitaloceanspaces.com/updates/JDS%20Labs%20Core-${pkgver}.AppImage"
        "LICENSE.jds-labs-core")
sha256sums=('68cae9734b31e674bb7f2fd9f6d4444981ca720e80bbb00d5b0939870cb2d1e6'
            'a75d4569aca00f9b8df5696067e3f9fdff49681549dcf56bb646d576db1835c7')

package() {
  # https://core.jdslabs.com/faq

  # allow firmware updates
  sudo tee /etc/udev/rules.d/50-jdslabs-dfu.rules > /dev/null << 'EOF'
SUBSYSTEM=="usb", ATTR{idVendor}=="152a", ATTR{idProduct}=="88fa", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="152a", ATTR{idProduct}=="8999", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="152a", ATTR{idProduct}=="88fc", TAG+="uaccess"
EOF

  # grant device permissions
  sudo usermod -aG uucp "$USER"
  sudo tee /etc/udev/rules.d/50-jdslabs-serial.rules > /dev/null << 'EOF'
KERNEL=="ttyACM*", ATTRS{idVendor}=="152a", ATTRS{idProduct}=="88fa", MODE="0666"
KERNEL=="ttyACM*", ATTRS{idVendor}=="152a", ATTRS{idProduct}=="8999", MODE="0666"
EOF
  sudo udevadm control --reload-rules
  sudo udevadm trigger

  # install appimage
  install -Dm 755 "JDS Labs Core-${pkgver}.AppImage" "${pkgdir}/usr/bin/jds-labs-core"

  # install license
  # https://jdslabs.com/support/terms/
  install -Dm 644 "LICENSE.jds-labs-core" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
