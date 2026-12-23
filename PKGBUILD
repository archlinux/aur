# Maintainer: Kowabunga
# Contributor: Kowabunga
# Contributor: yochananmarqos
# Contributor: bpierre
# Contributor: PedroHLC
# Contributor: rodrigo21

pkgname='vkpost'
pkgver=0.8.0
pkgrel=1
pkgdesc='A Vulkan and OpenGL Post Processing Layer For Linux. Next Gen vkBasalt.'
arch=('x86_64')
url='https://github.com/KowabungaOfficial/vkPost'
license=('Zlib')
depends=('glibc' 'gcc-libs' 'libx11')
makedepends=('glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'wayland' 'libxkbcommon')
optdepends=('reshade-shaders-git: collection of shaders to use with vkPost'
            'lib32-vkpost: 32-bit games'
            'wayland: key bindings in native Wayland games'
            'libxkbcommon: key bindings in native Wayland games')
source=("${url}/releases/download/v${pkgver}/vkPost-${pkgver}.tar.gz")
# updated with updpkgsums when releasing, the release workflow does it automatically
b2sums=('9a53d4da95bacb1f79254ddecf682690510678c527f0838f934e01a9d85a81337fee660984f5e3ce0e3c3ab36a4ddc04fe3fda1d167a85ae05d1c039488af6c3')
# the default config is read from /etc/vkPost.conf; pacman keeps local changes on upgrades (new defaults go to .pacnew)
backup=('etc/vkPost.conf')
install=vkpost.install

prepare() {
  cd "${srcdir}/vkPost-${pkgver}"
  # point the default config to the shaders from reshade-shaders-git
  sed -i 's|^#reshadeTexturePath = ""|reshadeTexturePath = "/opt/reshade/textures"|' \
    "config/vkPost.conf"
  sed -i 's|^#reshadeIncludePath = ""|reshadeIncludePath = "/opt/reshade/shaders"|' \
    "config/vkPost.conf"
}

build() {
  cd "${srcdir}/vkPost-${pkgver}"

  arch-meson \
    --buildtype=release \
    build
  ninja -C build
}

package() {
  cd "${srcdir}/vkPost-${pkgver}"

  DESTDIR="${pkgdir}" ninja -C build install
  mv "${pkgdir}/usr/share/vulkan/implicit_layer.d/vkPost.json" "${pkgdir}/usr/share/vulkan/implicit_layer.d/vkPost.x86_64.json"
  install -Dm 644 config/vkPost.conf "${pkgdir}/etc/vkPost.conf"
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
