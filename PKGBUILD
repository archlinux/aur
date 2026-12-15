pkgname=eta-touchdrv-git
pkgver=0.5.1.r60.gbcaa798
pkgrel=1
epoch=1
pkgdesc='Non-HID touchscreen dkms driver and daemons for Fatih IWBs. They are provided by Vestel.'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/vrdons/eta-touchdrv'
license=('GPL-3.0-or-later')

depends=('dkms' 'usbutils' 'systemd')
optdepends=('touchegg: Helper for touchscreen gestures (X11)'
            'touche: Touchscreen configuraton tool (X11)'
            'libinput-gestures: Helper for touchscreen gestures (Wayland)')
makedepends=('git')

source=("${pkgname}::git+${url}.git#branch=master")
sha256sums=('SKIP')
# Vendor daemons ship prebuilt (partly cross-arch) binaries; stripping them
# fails and a debug package would only duplicate them.
options=('!strip' '!debug')

pkgver() {
  cd "${srcdir}/${pkgname}"
  local base
  base=$(sed -n '1s/.*(\([0-9][^)]*\)).*/\1/p' debian/changelog)
  printf '%s.r%s.g%s' "${base:-0}" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  cd "${srcdir}/${pkgname}"

  install -d "${pkgdir}/usr/bin"
  cp -a bin/touch2 bin/touch4 "${pkgdir}/usr/bin/"

  install -Dm755 touchdrv_launcher \
    "${pkgdir}/usr/bin/touchdrv_launcher"

  install -Dm644 src/Makefile \
    "${pkgdir}/usr/src/${pkgname}-${pkgver}/Makefile"
  install -Dm644 src/OpticalDrv.c \
    "${pkgdir}/usr/src/${pkgname}-${pkgver}/OpticalDrv.c"
  install -Dm644 src/include/OpticalDrv.h \
    "${pkgdir}/usr/src/${pkgname}-${pkgver}/include/OpticalDrv.h"

  install -Dm644 dkms.conf \
    "${pkgdir}/usr/src/${pkgname}-${pkgver}/dkms.conf"
  sed -i \
    -e "s/^PACKAGE_NAME=.*/PACKAGE_NAME=\"${pkgname}\"/" \
    -e "s/#MODULE_VERSION#/${pkgver}/" \
    "${pkgdir}/usr/src/${pkgname}-${pkgver}/dkms.conf"

  install -Dm644 debian/eta-touchdrv@.service \
    "${pkgdir}/usr/lib/systemd/system/eta-touchdrv@.service"

  install -Dm644 debian/eta-touchdrv.udev \
    "${pkgdir}/usr/lib/udev/rules.d/60-eta-touchdrv.rules"

  install -Dm644 debian/eta-touchdrv.modules-load.conf \
    "${pkgdir}/usr/lib/modules-load.d/eta-touchdrv.conf"

  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 debian/copyright \
    "${pkgdir}/usr/share/doc/${pkgname}/copyright"
}
