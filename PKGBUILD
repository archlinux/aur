# Maintainer: Mr.Zero88 <huesmann.mats+aur@gmail.com>

pkgname=openvr-ignition-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Allows you to run Windows-only SteamVR drivers on Linux, using Wine/Proton"
arch=('x86_64')
url="https://github.com/BnuuySolutions/Ignition"
license=('MIT')
source=(
  "ignition-$pkgver.zip::https://github.com/BnuuySolutions/Ignition/releases/download/v$pkgver/Ignition-Linux-Windows.zip"
)
sha512sums=(
  '79d3553449c9ead90244dfc8c493c94c17aa5792591bb2eb74b4786f9f4de73e5825ab2d64b64d6c3c70af644b2ad69aa9f95f0ff2ab70400d347fbc77b0ddf9'
)
provides=('openvr-ignition')
conflicts=('openvr-ignition')

package() {
    install -d "$pkgdir/opt/ignition"
    install -m 755 -t "$pkgdir/opt/ignition" \
        ${srcdir}/driver_install.sh \
        ${srcdir}/driver_uninstall.sh \
        ${srcdir}/ignition_bridge.dll \
        ${srcdir}/ignition_server.exe \
        ${srcdir}/install_ignition.sh \
        ${srcdir}/launch_serverhelper.sh \
        ${srcdir}/libdriver_ignition.so \
        ${srcdir}/proton \
        ${srcdir}/wine_hidraw.reg
}
