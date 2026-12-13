# Maintainer: Fernando Araujo <xoykor>

pkgname=aic8800-pcie-dkms
pkgver=1.1.0
pkgrel=1
pkgdesc="Linux PCIe Wi-Fi 6 + internal USB Bluetooth DKMS driver for AICSemi AIC8800D80 / AIC8800M80P cards"
arch=('x86_64')
url="https://github.com/xoykor/aic8800-pcie"
license=('GPL-2.0-only' 'LicenseRef-AICSemi-Firmware')
depends=('dkms')
provides=('aic8800-pcie-dkms')
conflicts=('aic8800d80-pcie-dkms' 'aic8800d80-dkms' 'aic8800-dkms')
source=("${url}/releases/download/v${pkgver}/aic8800-pcie-${pkgver}.tar.gz")
sha256sums=('2289ba0f8bd79d3eed6d592603ab3a03183b07e5f49171f1902d10155c92fe49')

package() {
    cd "${srcdir}/aic8800-pcie-${pkgver}"

    # DKMS sources
    install -d "${pkgdir}/usr/src/aic8800-pcie-${pkgver}"
    cp -a Makefile dkms.conf drivers "${pkgdir}/usr/src/aic8800-pcie-${pkgver}/"

    # Firmware binaries
    install -d "${pkgdir}/usr/lib/firmware/aic8800D80" "${pkgdir}/usr/lib/firmware/aic8800D80X2"
    install -m 644 fw/aic8800D80/* "${pkgdir}/usr/lib/firmware/aic8800D80/"
    install -m 644 fw/aic8800D80X2/* "${pkgdir}/usr/lib/firmware/aic8800D80X2/"

    # Auto-load module at boot (Bluetooth uses mainline btusb)
    install -d "${pkgdir}/usr/lib/modules-load.d"
    printf "aic8800D80_fdrv\n" > "${pkgdir}/usr/lib/modules-load.d/aic8800-pcie.conf"
    chmod 644 "${pkgdir}/usr/lib/modules-load.d/aic8800-pcie.conf"

    # License
    install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
