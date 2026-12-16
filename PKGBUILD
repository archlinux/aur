# Maintainer: Lian <yichengxin7@gmail.com>
pkgname=lianwalld-bin
pkgver=7.0.0
pkgrel=1
pkgdesc="LianWall daemon - built-in Vulkan multi-output image/video wallpaper engine"
arch=('x86_64')
options=('!strip' '!debug')
url="https://github.com/Yueosa/lianwall"
license=('MIT')
depends=('glibc>=2.39' 'libplacebo.so=387-64' 'libavformat.so=63-64' 'libavcodec.so=63-64' 'libavutil.so=61-64' 'libswscale.so=10-64' 'vulkan-icd-loader' 'vulkan-driver' 'wayland' 'lcms2')
optdepends=('awww>=0.12.1: optional external image backend'
            'mpvpaper>=1.9: optional external video backend'
            'nvidia-utils: NVIDIA VRAM monitoring'
            'rocm-smi-lib: AMD VRAM monitoring')
provides=("lianwalld=$pkgver")
conflicts=('lianwalld')
source=("https://github.com/Yueosa/lianwall/releases/download/v${pkgver}/lianwalld_${pkgver}_linux_x86_64")
sha256sums=('1149a8517fbab8b7aac338a582ee6d230eef68874567fbb2a45b9e8f9a43114b')

package() {
    install -Dm755 "lianwalld_${pkgver}_linux_x86_64" "$pkgdir/usr/bin/lianwalld"
}
