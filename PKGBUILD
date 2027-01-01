# Maintainer: Kowabunga
# Contributor: Kowabunga
# Contributor: yochananmarqos
# Contributor: bpierre
# Contributor: PedroHLC
# Contributor: rodrigo21

pkgname='vkpost'
pkgver=1.6.1
pkgrel=1
pkgdesc='A Vulkan and OpenGL Post Processing Layer For Linux. Next Gen vkBasalt.'
arch=('x86_64')
url='https://github.com/KowabungaOfficial/vkPost'
license=('Zlib')
depends=('glibc' 'libgcc' 'libstdc++' 'libx11')
makedepends=('glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'wayland' 'libxkbcommon')
optdepends=('reshade-shaders-git: collection of shaders to use with vkPost'
            'lib32-vkpost: 32-bit games'
            'wayland: key bindings in native Wayland games'
            'libxkbcommon: key bindings in native Wayland games'
            'curl: downloading shaders with vkpost shaders install'
            'librashader: RetroArch shader presets (.slangp)'
            'libavif: HDR screenshots as AVIF'
            'python-gobject: the settings app (with gtk4 and libadwaita)'
            'gtk4: the settings app'
            'libadwaita: the settings app'
            'libxcb: the mouse in the settings menu, monitor names and the clipboard (X11)')
# GitHub's source archive of the release's tag ("Source code (tar.gz)" on the release page)
source=("vkPost-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# updated with updpkgsums when releasing, the release workflow does it automatically
b2sums=('489a8714782f6c8a23fa44ae80f799f179de56a542879d29650f1321bcb0daf3b983a8b0b617c017fd3f0e9cc868623d2e6a7618831ca1f67e0942289a9ee1b0')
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
  install -Dm 644 presets/*.conf -t "${pkgdir}/usr/share/vkPost/presets"
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
