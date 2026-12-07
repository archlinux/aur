# Maintainer: agony <27015 at riseup dot net>

pkgname=versitygw-bin
pkgver=1.12.0
pkgrel=1
pkgdesc='S3 object storage server for a filesystem (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/versity/versitygw'
license=('Apache-2.0')
depends=('bash')
provides=("versitygw=${pkgver}")
conflicts=('versitygw')
backup=('etc/versitygw.d/example.conf'
        'etc/versitygw.d/example-iam.conf')
_release="${url}/releases/download/v${pkgver}"
source=("versitygw-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
source_x86_64=("versitygw-${pkgver}-x86_64.tar.gz::${_release}/versitygw_v${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("versitygw-${pkgver}-aarch64.tar.gz::${_release}/versitygw_v${pkgver}_Linux_arm64.tar.gz")
sha256sums=('e6d0d149767e2b11862ebaec16f785f480ba2e423a60f16f2134fd941d7d6cf4')
sha256sums_x86_64=('15b44981a0e50e3c96eaa44c416b396a12122fe3f625e71f2db1c26cf36d508e')
sha256sums_aarch64=('3d7f2cf798db0d50029af945a713cf0377b67a50d314b0ad3f4b0fe47970d7b6')

package() {
  install -Dm755 "versitygw_v${pkgver}_Linux_"*/versitygw -t "${pkgdir}/usr/bin"
  cd "versitygw-${pkgver}"
  install -Dm644 extra/versitygw@.service -t "${pkgdir}/usr/lib/systemd/system"
  install -dm700 "${pkgdir}/etc/versitygw.d"
  install -m644 extra/example.conf extra/example-iam.conf -t "${pkgdir}/etc/versitygw.d"
  install -Dm644 extra/versitygw.sh "${pkgdir}/usr/share/bash-completion/completions/versitygw"
  install -Dm644 extra/versitygw.zsh "${pkgdir}/usr/share/zsh/site-functions/_versitygw"
  install -Dm644 extra/versitygw.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
