# Maintainer: Kowabunga
# Contributor: Kowabunga
# Contributor: yochananmarqos
# Contributor: bpierre
# Contributor: PedroHLC
# Contributor: rodrigo21

pkgname='lib32-vkpost'
pkgver=1.6.2
pkgrel=1
pkgdesc='A Vulkan and OpenGL Post Processing Layer For Linux (32-bit). Next Gen vkBasalt.'
arch=('x86_64')
url='https://github.com/KowabungaOfficial/vkPost'
license=('Zlib')
depends=('lib32-glibc' 'lib32-gcc-libs' 'lib32-libx11')
makedepends=('glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'lib32-wayland' 'lib32-libxkbcommon')
optdepends=('reshade-shaders-git: collection of shaders to use with vkPost'
            'lib32-wayland: key bindings in native Wayland games'
            'lib32-libxkbcommon: key bindings in native Wayland games'
            'vkpost: default config at /etc/vkPost.conf and the vkpost launcher')
# GitHub's source archive of the release's tag ("Source code (tar.gz)" on the release page)
source=("vkPost-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# updated with updpkgsums when releasing, the release workflow does it automatically
b2sums=('808f2915b1b5d3e33b4834691213db2cdd217e60679e1d4ac11f5ca431fb7266581d08c2d581374de05356412e6ae57a2eb1b20ea82988cb0f6b31b939df08c4')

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
  # the launcher is in vkpost, for 64 and 32-bit games
  rm "${pkgdir}/usr/bin/vkpost"
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
