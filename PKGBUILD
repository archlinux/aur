# Maintainer: DeepChirp <deepchirp@archlinuxcn.org>
# Contributor: flovo <flovo-git-commit at f-voegele dot de>

pkgname=katago-opencl
_pkgname=KataGo
pkgver=1.18.2
pkgrel=1
pkgdesc="GTP engine and self-play learning in Go (OpenCL backend)"
arch=('x86_64')
provides=('katago')
conflicts=('katago')
url="https://github.com/lightvector/${_pkgname}"
license=('MIT')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'libzip'
    'ocl-icd'
    'zlib'
)
makedepends=(
    'cmake'
    'ninja'
    'opencl-headers'
)
_models=(
    'kata1-tf3-b11c768-s12382M-d6533M.bin.gz'
)
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/lightvector/${_pkgname}/archive/refs/tags/v${pkgver}.tar.gz"
    "${_models[@]/#/https://media.katagotraining.org/uploaded/networks/models/kata1/}"
)
noextract=("${_models[@]}")
sha256sums=(
    'fefd554bfaf0daa00d97ac3a767c7aef8d303545b135b0fbf8bd6837772f8bf9'
    '956c98c653825131233ca63ffe39f2a2270db957faf8650cddc8a60165b438a1'
)

build() {
    local cmake_options=(
        -S "${_pkgname}-${pkgver}/cpp"
        -B build
        -G Ninja
        -D CMAKE_BUILD_TYPE=Release
        -D CMAKE_INSTALL_PREFIX=/usr
        -D USE_BACKEND=OPENCL
        -D NO_GIT_REVISION=1
    )
    cmake "${cmake_options[@]}"

    cmake --build build
}

package() {
    install -Dm755 "build/katago" -t "${pkgdir}/usr/bin"
    for _m in "${_models[@]}"; do
        install -Dm644 "${_m}" -t "${pkgdir}/usr/share/katago/networks"
    done
    install -Dm644 "${_pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
