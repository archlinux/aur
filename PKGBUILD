# Maintainer: Xuanjun Wen <wenxuanjun@yahoo.com>

pkgname=tuwunel-bin
pkgdesc="Official successor to conduwuit"
url="https://github.com/matrix-construct/tuwunel"
license=("Apache-2.0")
arch=("x86_64" "aarch64")
pkgver=2.1.1
_tag=v2.1.1
pkgrel=1
provides=("conduwuit" "tuwunel")
conflicts=("conduwuit")
options=(!strip !debug)
backup=("etc/tuwunel/tuwunel.toml")

source=("https://raw.githubusercontent.com/matrix-construct/tuwunel/${_tag}/LICENSE"
        "https://raw.githubusercontent.com/matrix-construct/tuwunel/${_tag}/tuwunel-example.toml"
        "https://raw.githubusercontent.com/matrix-construct/tuwunel/${_tag}/arch/tuwunel.service")
source_x86_64=("$pkgname-$pkgver-x86_64.zst::https://github.com/matrix-construct/tuwunel/releases/download/${_tag}/${_tag}-release-default-x86_64-v1-linux-gnu-tuwunel.zst")
source_aarch64=("$pkgname-$pkgver-aarch64.zst::https://github.com/matrix-construct/tuwunel/releases/download/${_tag}/${_tag}-release-default-aarch64-v8-linux-gnu-tuwunel.zst")

b2sums=('05c474bd372cbb4f52a93982812b2ff8d6a38df6168ad673c8c2a7662ae5a23932b666c0997efec85c13b8a622f2ea4817bc7dc1560f9ed48ff914403595cba7'
        'caf3d815f005053c5cc1e3d4fa9c65c23a51046471c38dbc24fd2b878ffb0dad9a2813ecd9f09a1baa9d1a0f40f502c8838cccfb0df859bde75c67f9e58f0e7d'
        'ff3b6d4e10d4351e9c87af857e7173c65cbe2429d3706e74ea595ca5f133fbd2d1bd19b386aafe8f840869cab145b99e75f49784ada72418d9c4974ae4e7a16e')
b2sums_x86_64=('678d134f97df7e3365b1d9de149d9e58804847e851eac1c6bf3f1aaa7a2df9f8ec7ddda60366ae3a83ff8729a9986e6cc6b01ae2e0194a451ad3d28af351fe06')
b2sums_aarch64=('a62fa5191af06dd34ab8fbddaf052727e9cd1c7d1d500b59fc7517fd85f719282e6748b6440d4825c0681cab646c8933e7b8df0528c48dc472fbbdd320121b71')

prepare() {
    zstd -df "${srcdir}/$pkgname-$pkgver-$CARCH.zst" -o "${srcdir}/tuwunel"
}

package() {
    install -Dm755 "${srcdir}/tuwunel" "${pkgdir}/usr/bin/tuwunel"
    install -Dm644 "${srcdir}/tuwunel.service" "${pkgdir}/usr/lib/systemd/system/tuwunel.service"
    install -Dm644 "${srcdir}/tuwunel-example.toml" "${pkgdir}/etc/tuwunel/tuwunel.toml"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
