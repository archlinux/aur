# Maintainer: devome <evinedeng@hotmail.com>
# Contributer: maz-1 <ohmygod19993@gmail.com>
# Contributer: plokid <910576949@qq.com>

pkgname=imewlconverter
pkgver=4.0.0
pkgrel=2
pkgdesc="深蓝词库转换：一款开源免费的输入法词库转换程序"
arch=('x86_64' 'armv7h' 'aarch64')
url="https://github.com/studyzy/${pkgname}"
license=('LicenseRef-PerryLink-GPLNC-1.0')
provides=("${pkgname}")
conflicts=("${pkgname}")
replaces=("${pkgname}"{-bin,-cli})
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('399fd1e5f9473616abb2b4298520015e8a98f1142c01f7e55bab8a7fac40ab5a')

prepare() {
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    export IMEWL_RELEASE_TAG="v${pkgver}"

    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen --locked -p imewl-app --bin imewlconverter
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "target/release/imewlconverter" "${pkgdir}/usr/bin/imewlconverter"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
