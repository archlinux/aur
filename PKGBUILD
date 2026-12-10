# Maintainer: patcito
# Builds from the release's prebuilt Exact tarball (the Exact app needs the
# Exact toolchain, so it is not compiled here).
pkgname=regina-app
pkgver=0.1.54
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
  "regina-exact-linux-x86_64.tar.gz::https://github.com/patcito/regina/releases/download/v0.1.54/regina-exact-linux-x86_64.tar.gz"
  "regina.desktop"
)
sha256sums=(
  '9623a2bff90a8fb01ff745d86ff233db7821773ff94495159d70fb6b594a648e'
  '9dffb67b9f974fad9afd3a297564042f5d1099605654c949565c0713dddb6811'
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
