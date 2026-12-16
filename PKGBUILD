# Maintainer: devome <evinedeng@hotmail.com>

pkgbase=ncmdump
pkgname=("${pkgbase}-cli" "${pkgbase}-gui")
pkgver=2.0.0
pkgrel=1
pkgdesc="Convert Netease Cloud Music ncm files to mp3/flac files."
arch=("x86_64" "aarch64")
url="https://github.com/taurusxin/${pkgbase}"
license=("MIT")
makedepends=("cmake" "cxxopts" "ninja" "nlohmann-json" "pango" "taglib")
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgbase}.desktop")
sha256sums=('300eafe4a420ed0fb8ac4a4a9416ee3d595459b106871834230b919202a834a6'
            '4d9455ad06b645822a9ab892d94299b365292a9c7207d208efdc85d190f33aff')

prepare() {
    cd "${pkgbase}-${pkgver}"
    sed -i 's|DESTINATION licenses|DESTINATION ${CMAKE_INSTALL_DATADIR}/licenses/${pkgname}|g' src/gui/CMakeLists.txt
}

build() {
    cmake -G Ninja -Wno-author \
        -S "${pkgbase}-${pkgver}" \
        -B build \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_TESTING=OFF \
        -DNCMDUMP_BUILD_SHARED=OFF \
        -DNCMDUMP_BUILD_GUI=ON
    cmake --build build
}

package_ncmdump-cli() {
    pkgdesc="Convert Netease Cloud Music ncm files to mp3/flac files (CLI)."
    depends=("taglib")
    provides=("${pkgbase}" "${pkgbase}-latest-bin")
    conflicts=("${pkgbase}" "${pkgbase}-latest-bin")
    replaces=("${pkgbase}")

    install -Dm755 "build/${pkgbase}"                 "${pkgdir}/usr/bin/${pkgbase}"
    install -Dm644 "${pkgbase}-${pkgver}/README.md"   "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${pkgbase}-${pkgver}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}

package_ncmdump-gui() {
    pkgdesc="Convert Netease Cloud Music ncm files to mp3/flac files (KerneTile GUI)."
    depends=("pango" "taglib")

    install -Dm755 "build/src/gui/${pkgbase}-gui"           "${pkgdir}/usr/bin/${pkgbase}-gui"
    install -Dm644 "build/_deps/kernetile-src/LICENSE"      "${pkgdir}/usr/share/licenses/${pkgname}/KerneTile.txt"
    install -Dm644 "build/_deps/kernetile-src/core/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/KerneTile-Core.txt"
    install -Dm644 "${pkgbase}-${pkgver}/LICENSE.txt"       "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
    install -Dm644 "${pkgbase}.desktop"                     "${pkgdir}/usr/share/applications/${pkgbase}.desktop"
}
