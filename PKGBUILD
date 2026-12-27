# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Pierce Thompson <pierce at insprill dot net>

_name=anime4kcpp
pkgname="${_name}"
pkgver=3.2.0
pkgrel=1
pkgdesc="A high performance anime upscaler"
arch=("x86_64")
url="https://github.com/TianZerL/Anime4KCPP"
license=('MIT' 'GPL-3.0-only') # Video module is GPLv3
conflicts=("${_name}-git")
depends=('opencv' 'ocl-icd' 'opencl-clhpp' 'ffmpeg' 'qt6-base' 'vapoursynth' 'avisynthplus' 'stb')
makedepends=('git' 'cmake' 'qt6-tools')

source=(
  "${_name}::git+https://github.com/TianZerL/Anime4KCPP.git#tag=v${pkgver}"
  "opencl-hpp-test-fixes.patch"
  "avisynth-detection-fixes.patch"
)
sha256sums=('1a088fd64367a95107cd2d23e29583d14df4ddee289b8367bfa6561fc7f06f49'
            'e8fde98e7fb89687eaf8cb1c716e233b0233840a2393471218ce23fe402244f8'
            '0a4d0b0ab4c665a7a36e23025659756920663e76aa216d870bdc754961d191b4')

prepare() {
    cd "${_name}"

    # Compile against QT6 instead of QT5.
    sed -i 's/find_package(QT NAMES Qt6 Qt5 COMPONENTS Widgets LinguistTools REQUIRED)/find_package(QT NAMES Qt6 COMPONENTS Widgets LinguistTools REQUIRED)/' cmake/dependency/qt.cmake

    # Fix a compiler error in ac_gui. Remove once fixed upstream!
    sed -i 's/gConfig.upscaler.processor.toLocal8Bit()/gConfig.upscaler.processor.toLocal8Bit().constData()/' gui/src/Upscaler.cpp

    # Apply patch to make OpenCL HPP test work
    patch -p1 -i ../opencl-hpp-test-fixes.patch

    # Apply patch to make Avisynth detection work
    patch -p1 -i ../avisynth-detection-fixes.patch
}

build() {
    cd "${_name}"

    mkdir -p build && cd build

    # AC_PRESET_RELEASE without CUDA and with LTO
    cmake .. \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DAC_PATH_STB=/usr/include/stb \
        -DAC_PATH_AVISYNTH_SDK=/usr/include/avisynth \
        -DAC_CORE_WITH_OPENCL=ON -DAC_CORE_ENABLE_FAST_MATH=ON \
        -DAC_BUILD_CLI=ON -DAC_BUILD_GUI=ON -DAC_BUILD_VIDEO=ON \
        -DAC_BUILD_FILTER_AVISYNTH_VAPOURSYNTH=ON -DAC_ENABLE_LTO=ON

    cmake --build . --config Release -j$(nproc) 
}

package() {
    cd "${_name}"

    # Binaries
    install -Dm755 "build/bin/ac_cli" "$pkgdir/usr/bin/ac_cli"
    install -Dm755 "build/bin/ac_gui" "$pkgdir/usr/bin/ac_gui"

    # Filters
    install -Dm644 "build/bin/libac_filter_avs_vs.so" "$pkgdir/usr/lib/vapoursynth/libac_filter_avs_vs.so"

    # License and Docs
    install -Dm644 "LICENSE-MIT" -t "$pkgdir/usr/share/licenses/${pkgname}"
    install -Dm644 "LICENSE-GPLv3" -t "$pkgdir/usr/share/licenses/${pkgname}"
    install -Dm644 "readme.md" -t "$pkgdir/usr/share/doc/${pkgname}"
}

