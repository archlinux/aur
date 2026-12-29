# Maintainer: Gonzalo Exequiel Pedone <hipersayan DOT x AT gmail DOT com>
# Contributor: drakkan <nicola.murino at gmail dot com>

_android_arch=aarch64

pkgname=android-${_android_arch}-libpsl
pkgver=0.23.3
pkgrel=2
arch=('any')
pkgdesc="Public Suffix List library (Android ${_android_arch})"
url='https://github.com/rockdaboot/libpsl'
license=('MIT')
groups=('android-libpsl')
depends=("android-${_android_arch}-libidn2"
         "android-${_android_arch}-libunistring")
makedepends=('android-meson'
             "android-${_android_arch}-libxslt")
options=(!strip !buildflags staticlibs !emptydirs)
source=("https://github.com/rockdaboot/libpsl/releases/download/${pkgver}/libpsl-${pkgver}.tar.gz")
sha256sums=('93941f85a1e7bd593fa94f299233cb5dfc91cd144fd9a78a6ceb75001c5b03be')

build() {
    cd "${srcdir}/libpsl-${pkgver}"
    source android-env ${_android_arch}

    # Meson 1.13 交叉编译时会把 libidn2 的绝对路径 rpath 过滤成空的
    # -Wl,-rpath,，lld 会把后面的 --start-group 当成 rpath 参数并报
    # "stray --end-group"。显式把 lib 目录作为外部 rpath 传进去，
    # 既避免空参数，也让产物带上正确的 RUNPATH。
    android-${_android_arch}-meson build \
        -D strip=true \
        -D docs=false \
        -D tests=false \
        -D runtime=libidn2 \
        -D "c_link_args=${LDFLAGS} -Wl,-rpath,${ANDROID_PREFIX_LIB}"
    ninja -C build
}

package() {
    cd "${srcdir}/libpsl-${pkgver}"
    source android-env ${_android_arch}

    DESTDIR="${pkgdir}" ninja install -C build
    rm -rf "${pkgdir}/${ANDROID_PREFIX_BIN}"
    rm -rf "${pkgdir}/${ANDROID_PREFIX_SHARE}"
    ${ANDROID_STRIP} -g "${pkgdir}/${ANDROID_PREFIX_LIB}"/*.a || true
    ${ANDROID_STRIP} -g --strip-unneeded "${pkgdir}/${ANDROID_PREFIX_LIB}"/*.so

    install -vDm 644 COPYING -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
