# Maintainer: Kowabunga
# Contributor: Kowabunga
# Contributor: yochananmarqos
# Contributor: bpierre
# Contributor: PedroHLC
# Contributor: rodrigo21

pkgname='lib32-vkpost'
pkgver=0.6.2
pkgrel=1
pkgdesc='A Vulkan Post Processing Layer For Linux (32-bit). Next Gen vkBasalt.'
arch=('x86_64')
url='https://github.com/KowabungaOfficial/vkPost'
license=('Zlib')
depends=('lib32-glibc' 'lib32-gcc-libs' 'lib32-libx11')
makedepends=('glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'lib32-wayland' 'lib32-libxkbcommon')
optdepends=('reshade-shaders-git: collection of shaders to use with vkPost'
            'lib32-wayland: key bindings in native Wayland games'
            'lib32-libxkbcommon: key bindings in native Wayland games'
            'vkpost: default config at /etc/vkPost.conf')
source=("${url}/releases/download/v${pkgver}/vkPost-${pkgver}.tar.gz")
# updated with updpkgsums when releasing, the release workflow does it automatically
b2sums=('d8c7a75cce8e27d52b212c4d38a9eed0d3ee43d30e76e5309c915f48c54b92a891d9d6b55511f9235a0d5391f87cdf428c64ccbd6aa258fe6a8370c81607ad35')

build() {
  cd "${srcdir}/vkPost-${pkgver}"

  ASFLAGS+=" --32"
  CFLAGS+=" -m32"
  CXXFLAGS+=" -m32"
  LDFLAGS+=" -m32"
  PKG_CONFIG_PATH=/usr/lib32/pkgconfig \
  arch-meson \
    --buildtype=release \
    --libdir=lib32 \
    -Dwith_json=true \
    build
  ninja -C build
}

package() {
  cd "${srcdir}/vkPost-${pkgver}"

  DESTDIR="${pkgdir}" ninja -C build install
  mv "${pkgdir}/usr/share/vulkan/implicit_layer.d/vkPost.json" "${pkgdir}/usr/share/vulkan/implicit_layer.d/vkPost.x86.json"
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
