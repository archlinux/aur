# Maintainer: patcito
# Builds from the release's prebuilt Exact tarball (the Exact app needs the
# Exact toolchain, so it is not compiled here).
pkgname=regina-app
pkgver=0.1.47
pkgrel=1
pkgdesc="Regina desktop terminal for regina-core hosts (Exact build)"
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
  'regina-core: local persistent terminal daemon (regina-core / rgn)'
)
conflicts=('regina-app-bin')
options=('!strip' '!debug')
source=(
  "regina-exact-linux-x86_64.tar.gz::https://github.com/patcito/regina/releases/download/v0.1.47/regina-exact-linux-x86_64.tar.gz"
  "regina.desktop"
)
sha256sums=(
  'c617fbf4ae26f1a0cadfcdf5feaf4ab769f4e2927f3d297d3b92463d82f20da0'
  '34f4fd9a63bf66de42c79030efd8a02938a839b62e388cf39c2531eb865f1bfc'
)
noextract=("regina-exact-linux-x86_64.tar.gz")

package() {
  # Regina's desktop app is the Exact build.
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
  ln -s /usr/lib/regina-app/regina "${pkgdir}/usr/bin/regina"
  # The command line (regina-app do, ls, commands, status, check) is its own binary.
  install -Dm755 bin/regina-app "${pkgdir}/usr/bin/regina-app"
  install -Dm644 share/icons/hicolor/1024x1024/apps/com.patcito.regina.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/regina.png"
  install -Dm644 "${srcdir}/regina.desktop" "${pkgdir}/usr/share/applications/regina.desktop"
}
