# Maintainer: patcito
# Builds from the release's prebuilt Exact tarball (the Exact app needs the
# Exact toolchain, so it is not compiled here).
pkgname=regina-app
pkgver=0.1.33
pkgrel=1
pkgdesc="Regina desktop terminal for herdr-core hosts (Exact build; replaces the herdr-app GPUI app, which is no longer packaged)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
depends=(
  'glibc'
  'wayland'
  'libxkbcommon'
  'vulkan-icd-loader'
  'hicolor-icon-theme'
)
optdepends=(
  'wl-clipboard: system clipboard copy and paste in the terminal'
  'vulkan-swrast: software Vulkan for machines without a GPU driver'
  'regina-core: local persistent terminal daemon (herdr-core / rgn)'
)
provides=('herdr-app')
conflicts=('herdr-app' 'regina-app-bin')
options=('!strip' '!debug')
source=(
  "regina-exact-linux-x86_64.tar.gz::https://github.com/patcito/regina/releases/download/v0.1.33/regina-exact-linux-x86_64.tar.gz"
  "regina.desktop"
)
sha256sums=(
  '62e9abc6c6e64c3418b6dcd97d2b62004e3d1d58e4e1f8414b8cb1e9635ce32e'
  '8614f1a2128351a49541f0988718dce84c449d27a7b40e93d4769a993c09b1f6'
)
noextract=("regina-exact-linux-x86_64.tar.gz")

package() {
  # Regina's desktop app is the Exact build (the old herdr-app GPUI app is gone).
  # The release tarball has one top folder, regina-exact-linux-<sha8>.
  bsdtar -xf "${srcdir}/regina-exact-linux-x86_64.tar.gz" -C "${srcdir}" --strip-components=1
  cd "${srcdir}"
  # The host opens libregina_gpu.so from beside itself, so the three stay together.
  install -Dm755 bin/regina-linux "${pkgdir}/usr/lib/regina-app/regina-linux"
  install -Dm755 bin/libregina_gpu.so "${pkgdir}/usr/lib/regina-app/libregina_gpu.so"
  install -Dm755 bin/regina "${pkgdir}/usr/lib/regina-app/regina"
  # The files the app names by path (the logo): the launcher points EXACT_ASSETS at this folder.
  install -d "${pkgdir}/usr/lib/regina-app/assets"
  cp -R bin/assets/. "${pkgdir}/usr/lib/regina-app/assets/"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/regina-app/regina "${pkgdir}/usr/bin/regina-app"
  # The name the GPUI app installed under, so old scripts keep working.
  ln -s regina-app "${pkgdir}/usr/bin/herdr-app"
  install -Dm644 share/icons/hicolor/1024x1024/apps/com.patcito.regina.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/regina.png"
  install -Dm644 "${srcdir}/regina.desktop" "${pkgdir}/usr/share/applications/regina.desktop"
}
