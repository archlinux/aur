# Maintainer: agony <27015 at riseup dot net>

pkgname=whodb-bin
pkgver=0.145.0
_bin=whodb-0.145.0
pkgrel=1
pkgdesc='Database workspace with a web UI (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'riscv64')
url='https://github.com/clidey/whodb'
license=('Apache-2.0')
depends=('glibc')
depends_x86_64=('libgcc' 'libstdc++')
depends_aarch64=('libgcc' 'libstdc++')
provides=("whodb=${pkgver}")
conflicts=('whodb')
backup=('etc/conf.d/whodb')
install=whodb.install
_release="${url}/releases/download/${pkgver}"
source=('whodb.conf'
        'whodb.service'
        'whodb.sysusers'
        "whodb-${pkgver}-NOTICE::https://raw.githubusercontent.com/clidey/whodb/${pkgver}/NOTICE")
source_x86_64=("${_release}/${_bin}-linux-amd64")
source_aarch64=("${_release}/${_bin}-linux-arm64")
source_armv7h=("${_release}/${_bin}-linux-armv7")
source_riscv64=("${_release}/${_bin}-linux-riscv64")
sha256sums=('94de90ec29ed45fef786194d005b6011ddcdf4dff923448920cb11054f1c4055'
            'f90fb36508968f08d52f0b859bbd8a0b0a36e6258e78ed105fd7e6dd78a6ddbc'
            '907874f38c2748569413955d5722119c9c855efabbbfe30a5a8c7dec8e2e803e'
            '37540f248340b95d3a57125a8c5bda9a5a5cd332ec747d0ca15e2d7b83c5f4c0')
sha256sums_x86_64=('58f211257d44871d30257ca776af5b7a562b946b5132544ff706cd92d3f4e222')
sha256sums_aarch64=('74ebc093246b04d69aa982d12ca6e42e8a8aaff831e8277f64b98a43c2b8ae83')
sha256sums_armv7h=('6a33ed7b48e934043e7fd001715eb59b61b6a0da7b22a7d1ad02aacaba320d89')
sha256sums_riscv64=('446e9978ed796f3168d7d2cffb84010e51e93247f779a0b3893d2714c2f08bcc')

package() {
  install -Dm755 "${_bin}"-linux-* "${pkgdir}/usr/bin/whodb-server"
  install -Dm600 whodb.conf "${pkgdir}/etc/conf.d/whodb"
  install -Dm644 whodb.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 whodb.sysusers "${pkgdir}/usr/lib/sysusers.d/whodb.conf"
  install -Dm644 "whodb-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
