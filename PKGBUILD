# Maintainer: Xuanjun Wen <wenxuanjun@yahoo.com>

pkgname=tuwunel-bin
pkgdesc="Official successor to conduwuit"
url="https://github.com/matrix-construct/tuwunel"
license=("Apache-2.0")
arch=("x86_64" "aarch64")
pkgver=2.1.0
_tag=v2.1.0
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
        'a8be732db9e92ef2aadafa679c54fc476cbb77d3bbe32fe1e3563bdeb3882a556c6f645143a9339ff46b7e0d17a384067333bf88d0610d388f3041a0d7005b9a'
        'ff3b6d4e10d4351e9c87af857e7173c65cbe2429d3706e74ea595ca5f133fbd2d1bd19b386aafe8f840869cab145b99e75f49784ada72418d9c4974ae4e7a16e')
b2sums_x86_64=('a4df75d2b64adcb078785b6c4f3e359dd0e067ca1dc9354a7bcde55461d45ce10a6286b5d983a9f44006c85434910a1db5b6d68794290f7ae62d34362458984c')
b2sums_aarch64=('603539578e87da5aa5ba562135a52223a651237bd54f66631c70bc57f49012d2b69e6493887cb2683eb33f0fb885ecba88c9d0bb6775e8281d9fa51efcc5eb8c')

prepare() {
    zstd -df "${srcdir}/$pkgname-$pkgver-$CARCH.zst" -o "${srcdir}/tuwunel"
}

package() {
    install -Dm755 "${srcdir}/tuwunel" "${pkgdir}/usr/bin/tuwunel"
    install -Dm644 "${srcdir}/tuwunel.service" "${pkgdir}/usr/lib/systemd/system/tuwunel.service"
    install -Dm644 "${srcdir}/tuwunel-example.toml" "${pkgdir}/etc/tuwunel/tuwunel.toml"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
