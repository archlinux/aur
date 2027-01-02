# Maintainer: Rocinante <naiwertm@yahoo.de>
# Contributor: K4YT3X <aur@k4yt3x.com>
# Contributor: Antoine Viallon <antoine+aur@lesviallon.fr>
pkgname=video2x-ncnn-fix
_pkgname=video2x
pkgver=6.4.0
pkgrel=1
pkgdesc="Video2X video upscaling and frame interpolation with the ncnn compatibility backport"
arch=('x86_64')
url="https://github.com/k4yt3x/video2x"
license=('AGPL-3.0-only')
depends=('ffmpeg' 'ncnn' 'openmp' 'vulkan-driver' 'spdlog' 'boost-libs')
provides=("video2x=${pkgver}")
conflicts=('video2x')
makedepends=('git' 'cmake' 'clang' 'vulkan-headers' 'boost')

_realesrgan=c1f255524f79566c40866b38e5e65b40adf77eee
_realcugan=d9c5a7eb4c8475af6110496c27c3d1f702f9b96a
# Backport ncnn compatibility until the release includes this RIFE update.
# https://github.com/k4yt3x/video2x/commit/d848db037a797d68bdc3301798a0be1450398002
_rife=f1de3a97c49e1bed4a625aa8eef92586a4871e74
source=("git+${url}.git#tag=${pkgver}"
        "git+https://github.com/k4yt3x/librealesrgan-ncnn-vulkan.git#commit=${_realesrgan}"
        "git+https://github.com/k4yt3x/librealcugan-ncnn-vulkan.git#commit=${_realcugan}"
        "git+https://github.com/k4yt3x/librife-ncnn-vulkan.git#commit=${_rife}")

b2sums=('9ef95c906046fbfa8f4514b0be90ff5375248af1c48cf20d022d19a6ab64f1ed9f0d83c39b300761b1ad34dfe4b52cc7020412d50085bd73c912b984109276f6'
        '9135b4a5268c43377b668cf78d65edaa7d3b883f8ad0e4c515ad30f0fca2643003d19456f8db31280166525cf7fe5fcf582913694763c341a683f364fcc4e289'
        '699623c532442c84b95a70d6f322dd50c899ddb1e639afa0470a095a510bc10e76d601cfe886ff633117a92c8eb6ddd40e98a674b138a75b1ab4aef89a2db3c5'
        'b70de8f26bff7d278df7c52392f9e98fdb41a240e07418aac1262b1c7c4bb17dd39bb46bad23ebd007ae950e238d2a36bd58e124490caa77b3b02a0159f0b122')

prepare() {
    local lib dest
    for lib in librealesrgan librealcugan librife; do
        dest="${srcdir}/${_pkgname}/third_party/${lib}_ncnn_vulkan"
        rm -rf -- "$dest"
        mkdir -p "$dest"
        git -C "${srcdir}/${lib}-ncnn-vulkan" archive HEAD | bsdtar -xf - -C "$dest"
    done
}

build() {
    cmake -B build -S "${_pkgname}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_CXX_COMPILER=clang++ \
        -DVIDEO2X_USE_EXTERNAL_NCNN=ON \
        -DVIDEO2X_USE_EXTERNAL_SPDLOG=ON \
        -DVIDEO2X_USE_EXTERNAL_BOOST=ON \
        -DVIDEO2X_ENABLE_NATIVE=OFF
    cmake --build build --config Release --parallel
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "${_pkgname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${_pkgname}/"
}
