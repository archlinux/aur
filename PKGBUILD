# Maintainer: JasonLandbridge
# Packaging repository: https://github.com/JasonLandbridge/Arch-Linux-AUR-Packages-Updater/tree/main/recompia-bin

pkgname=recompia-bin
pkgver=0.28.10 # renovate: datasource=github-releases depName=Dittobyte/Recompia versioning=semver-coerced
pkgrel=1
pkgdesc="Pokopia recompilation launcher with multiplayer support (requires game files)"
arch=('x86_64')
url="https://github.com/Dittobyte/Recompia"
license=('GPL-3.0-only' 'MIT' 'BSD-3-Clause' 'Apache-2.0' 'CC0-1.0' 'custom')
depends=('bash' 'coreutils' 'glibc' 'libgcc' 'libstdc++' 'fuse2' 'gtk3' 'webkit2gtk-4.1' 'vulkan-icd-loader' 'xdg-utils')
optdepends=('steam: install Proton Experimental to build shaders and run the game'
            'umu-launcher: alternative Proton runner without Steam'
            'wine: alternative Windows runtime')
provides=('recompia')
conflicts=('recompia')
options=('!strip' '!debug')
source=("Recompia-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/Recompia-${pkgver}-linux-x86_64.tar.gz"
        'recompia'
        'recompia.desktop')
sha256sums=('5b017ff5d9032db1e3a0cc013170ff61d9be96f1bc2277d4a94ac560753c7129'
            'daf607e9694adffb76a967c6863c4bc959a7bb274a59e9fbbeca2a1bb44f5806'
            '9e5e3c9c8cb09a8e65b35031c3c1ab91cee072871fe1e22fa8611defeec1dbb0')

prepare() {
  chmod +x "Recompia-${pkgver}/PokopiaLauncher.AppImage"
  "${srcdir}/Recompia-${pkgver}/PokopiaLauncher.AppImage" --appimage-extract >/dev/null
}

package() {
  install -dm755 "${pkgdir}/opt/recompia"
  cp -r "${srcdir}/Recompia-${pkgver}/." "${pkgdir}/opt/recompia/"
  printf '%s\n' "${pkgver}-${pkgrel}" > "${pkgdir}/opt/recompia/.package-version"
  install -Dm755 "${srcdir}/recompia" "${pkgdir}/usr/bin/recompia"
  install -Dm644 "${srcdir}/recompia.desktop" "${pkgdir}/usr/share/applications/recompia.desktop"
  install -Dm644 "${srcdir}/squashfs-root/.DirIcon" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/recompia.png"
  install -Dm644 "${srcdir}/Recompia-${pkgver}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  cp -r "${srcdir}/Recompia-${pkgver}/licenses/." "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -Dm644 "${srcdir}/Recompia-${pkgver}/assets/prompts/LICENSE-Kenney-InputPrompts.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-Kenney-InputPrompts.txt"
}
