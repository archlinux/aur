# Maintainer: Fernando Araujo <xoykor>

pkgname=aic8800-pcie-dkms
pkgver=1.1.3
pkgrel=1
pkgdesc="Linux PCIe Wi-Fi 6 + internal USB Bluetooth DKMS driver for AICSemi AIC8800D80 / AIC8800M80P cards"
arch=('x86_64')
url="https://github.com/xoykor/aic8800-pcie"
license=('GPL-2.0-only' 'LicenseRef-AICSemi-Firmware')
depends=('dkms')
provides=('aic8800-pcie-dkms')
conflicts=('aic8800d80-pcie-dkms' 'aic8800d80-dkms' 'aic8800-dkms')
source=("${url}/releases/download/v${pkgver}/aic8800-pcie-${pkgver}.tar.gz")
sha256sums=('02b046917341b877bd6d0bec242fdf22927fe7c70e490e8f6091ce230a0525f5')

package() {
    cd "${srcdir}/aic8800-pcie-${pkgver}"

    # DKMS sources
    install -d "${pkgdir}/usr/src/aic8800-pcie-${pkgver}"
    cp -a Makefile dkms.conf drivers "${pkgdir}/usr/src/aic8800-pcie-${pkgver}/"

    # Firmware binaries
    install -d "${pkgdir}/usr/lib/firmware/aic8800D80" "${pkgdir}/usr/lib/firmware/aic8800D80X2"
    install -m 644 fw/aic8800D80/* "${pkgdir}/usr/lib/firmware/aic8800D80/"
    install -m 644 fw/aic8800D80X2/* "${pkgdir}/usr/lib/firmware/aic8800D80X2/"

    # Isolated udev rules and helper for internal USB BT (a69c:8d85/8d95/8d81)
    install -Dm 755 udev/aic8800-pcie-bt-bind.sh \
        "${pkgdir}/usr/lib/aic8800-pcie/aic8800-pcie-bt-bind.sh"
    install -Dm 644 udev/99-aic8800-pcie-bt.rules \
        "${pkgdir}/usr/lib/udev/rules.d/99-aic8800-pcie-bt.rules"
    sed -i 's|/usr/local/libexec/aic8800-pcie-bt-bind.sh|/usr/lib/aic8800-pcie/aic8800-pcie-bt-bind.sh|g' \
        "${pkgdir}/usr/lib/udev/rules.d/99-aic8800-pcie-bt.rules"
    install -Dm 644 udev/90-aic8800-pcie-nm.conf \
        "${pkgdir}/usr/lib/NetworkManager/conf.d/90-aic8800-pcie.conf"

    # Auto-load modules at boot
    install -d "${pkgdir}/usr/lib/modules-load.d"
    printf "aic_btusb\naic8800D80_fdrv\n" > "${pkgdir}/usr/lib/modules-load.d/aic8800-pcie.conf"
    chmod 644 "${pkgdir}/usr/lib/modules-load.d/aic8800-pcie.conf"

    # License
    install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
