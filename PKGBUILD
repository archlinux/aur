# Maintainer: agony <27015 at riseup dot net>

pkgname=whodb-bin
pkgver=0.141.0
_bin=whodb-0.141.0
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
sha256sums_x86_64=('a262c352e32bbcc84fbe2fd32db33c6eb89ddc2e40f4fe41118cfcc01c628690')
sha256sums_aarch64=('bf8675d51d2992f108ed2a65892304ff450fff67aff7ef25099a97df778c0236')
sha256sums_armv7h=('9f0e21b39a71f45f1b709d4e4f6d5826f8d5b791a25169d723280050c53ebd97')
sha256sums_riscv64=('94b3d7483519a23a5a262d85362181a43f0fd95c671f80069b0746f1a25a8667')

package() {
  install -Dm755 "${_bin}"-linux-* "${pkgdir}/usr/bin/whodb-server"
  install -Dm600 whodb.conf "${pkgdir}/etc/conf.d/whodb"
  install -Dm644 whodb.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 whodb.sysusers "${pkgdir}/usr/lib/sysusers.d/whodb.conf"
  install -Dm644 "whodb-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
