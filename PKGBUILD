# Maintainer: Lian <yichengxin7@gmail.com>
pkgname=lianwalld-bin
pkgver=6.0.4
pkgrel=1
pkgdesc="LianWall daemon - built-in Vulkan image/video wallpaper engine"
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
sha256sums=('451e6a4f5ac5c95982849061cf0c26e4c2319ce4eff7a7e35a1639fdc0fd3fe2')

package() {
    install -Dm755 "lianwalld_${pkgver}_linux_x86_64" "$pkgdir/usr/bin/lianwalld"
}
