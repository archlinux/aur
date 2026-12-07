# Maintainer: Twilight0 <https://github.com/Twilight0>
pkgname=dell-xps-brightness-dkms
pkgver=1.1.0
pkgrel=1
pkgdesc="DKMS driver for Dell XPS L702X EC hardware brightness keys (Fn+F4 / Fn+F5)"
arch=('any')
url="https://github.com/Twilight0/dell-xps-brightness-dkms"
license=('GPL-2.0-or-later')
depends=('dkms')
source=("dell-xps-brightness.c"
        "Makefile"
        "dkms.conf"
        "dell-xps-brightness.conf")
sha256sums=('6e30e6c757f875310ee9424c7c42acacfbf575419b37a31aca616557934a0cb9'
            '195e4eba170daba9e256838b8a93ffaba3c4a3a2ee9bcfca7b6ebf5a353e39c2'
            '5270aae64383445a1c57d6aa1e807eb71c60a7a848d07a35c497574a95b9c736'
            '72d0efb0a0dc01a072200f6302b6de7aa34d07421e035de9307e3a32c7699e6d')

package() {
    local dkms_dir="${pkgdir}/usr/src/${pkgname%-dkms}-${pkgver}"

    install -dm755 "${dkms_dir}"
    install -m644 "${srcdir}/dell-xps-brightness.c" "${dkms_dir}/"
    install -m644 "${srcdir}/Makefile" "${dkms_dir}/"
    install -m644 "${srcdir}/dkms.conf" "${dkms_dir}/"

    install -Dm644 "${srcdir}/dell-xps-brightness.conf" "${pkgdir}/usr/lib/modules-load.d/dell-xps-brightness.conf"
}
