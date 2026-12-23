# Maintainer: Kowabunga
# Contributor: Kowabunga
# Contributor: yochananmarqos
# Contributor: bpierre
# Contributor: PedroHLC
# Contributor: rodrigo21

pkgname='lib32-vkpost'
pkgver=0.7.0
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
b2sums=('705df518548c6eb69c369a2b443813f584833b99aef352dabf38022517269dfc830eb78bb34894a8e6a34dd071a7bf9236d3381ffd6cb15c51d2bb566fd2e7a5')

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
