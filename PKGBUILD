# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=gst-plugins-intel-msdk-git
pkgver=1.3.3.rc9.r79.ga046c84
pkgrel=1
pkgdesc='GStreamer plugins for Intel Media SDK (MSDK) (git version)'
arch=('x86_64')
url='https://github.com/intel/gstreamer-media-SDK/'
license=('LGPL-2.1-or-later')
depends=(
    'glib2'
    'glibc'
    'gst-plugins-bad-libs'
    'gst-plugins-base-libs'
    'gstreamer'
    'intel-media-sdk'
    'libdrm'
    'libgl'
    'libmfx'
    'libsystemd'
    'libva'
    'libxcb'
    'libxrandr'
    'wayland')
makedepends=(
    'cmake'
    'git')
provides=('gst-plugins-intel-msdk')
conflicts=('gst-plugins-intel-msdk')
options=('!lto')
source=('git+https://github.com/intel/gstreamer-media-SDK.git'
        '010-gst-plugins-intel-msdk-fix-intel-media-sdk-directories.patch'
        '020-gst-plugins-intel-msdk-fix-link-and-install.patch'
        '030-gst-plugins-intel-msdk-fix-for-gst-plugins-bad-1.18.patch'::'https://github.com/intel/gstreamer-media-SDK/commit/56a6e15db043f98c40366f01adf1f4b3f0fba2eb.patch'
        '040-gst-plugins-intel-msdk-fix-for-gst-plugins-base-1.26.patch')
sha256sums=('SKIP'
            '3481788e701b77c1abb3d2106ebc67756d50fbb0125a2a76645ffc9eb062d296'
            'b585d73d0cdb6ebef14a5353dcef81fa011373972ea86fcf980c05f353d06d70'
            'ec25afeb0008989e04cba225bad67a8db5d0e034b97257c0e0a85813867ad23d'
            '42413b5f2c6da1e317e3774d2d96cb618cbacdfb340e284c67090d3fbd175936')

prepare() {
    patch -d gstreamer-media-SDK -Np1 -i "${srcdir}/010-gst-plugins-intel-msdk-fix-intel-media-sdk-directories.patch"
    patch -d gstreamer-media-SDK -Np1 -i "${srcdir}/020-gst-plugins-intel-msdk-fix-link-and-install.patch"
    patch -d gstreamer-media-SDK -Np1 -i "${srcdir}/030-gst-plugins-intel-msdk-fix-for-gst-plugins-bad-1.18.patch"
    patch -d gstreamer-media-SDK -Np1 -i "${srcdir}/040-gst-plugins-intel-msdk-fix-for-gst-plugins-base-1.26.patch"
}

pkgver() {
    git -C gstreamer-media-SDK describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//;s/_/\./'
}

build() {
    # fix warning: "_FORTIFY_SOURCE" redefined
    # note: upstream forces _FORTIFY_SOURCE=2
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=?/}"
    
    cmake -B build -S gstreamer-media-SDK \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DCMAKE_POLICY_VERSION_MINIMUM:STRING='3.5' \
        -DMFX_DECODER:BOOL='ON' \
        -DUSE_HEVC_DECODER:BOOL='ON' \
        -DUSE_HEVC_10BIT_DECODER:BOOL='ON' \
        -DUSE_VP8_DECODER:BOOL='ON' \
        -DUSE_VP9_DECODER:BOOL='ON' \
        -DMFX_ENCODER:BOOL='ON' \
        -DMFX_H264_ENCODER:BOOL='ON' \
        -DMFX_H265_ENCODER:BOOL='ON' \
        -DMFX_MPEG2_ENCODER:BOOL='ON' \
        -DMFX_JPEG_ENCODER:BOOL='ON' \
        -DMFX_VPP:BOOL='ON' \
        -DMFX_SINK:BOOL='ON' \
        -DWITH_WAYLAND:BOOL='ON' \
        -DWITH_X11:BOOL='ON' \
        -DUSE_WAYLAND_RENDERER:BOOL='ON' \
        -DUSE_DRI3_RENDERER:BOOL='ON' \
        -DUSE_EGL_RENDERER:BOOL='ON' \
        -DMFX_SINK_BIN:BOOL='ON' \
        -DWITH_MSS_2016:BOOL='OFF' \
        -DMFX_VC1_PARSER:BOOL='ON' \
        -Wno-author
    make -C build
}

package() {
    make -C build DESTDIR="$pkgdir" install
}
