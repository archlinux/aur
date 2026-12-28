# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vlang-science-studio-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Reactive scientific computing workbench and desktop app (prebuilt binary)"
arch=('x86_64')
url="https://vlang-science.github.io/studio/"
license=('MIT')
depends=(
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup3'
  'sqlite'
  'webkit2gtk-4.1'
)
provides=('vlang-science-studio')
conflicts=('vlang-science-studio')
options=('!strip' '!debug')
source_x86_64=(
  "studio-v${pkgver}-linux-x86_64.tar.gz::https://github.com/vlang-science/studio/releases/download/v${pkgver}/studio-v${pkgver}-linux-x86_64.tar.gz"
  "vlang-science-studio-${pkgver}-LICENSE::https://raw.githubusercontent.com/vlang-science/studio/v${pkgver}/LICENSE"
)
sha256sums_x86_64=(
  'add99ba801b17c90db27b6d19bbe61d520a1ea9e9fdda0f6b73b3442d3b03700'
  'f47fa0b3409efd551d50697a59a6259db2c7815ec161cf92a36320ac3a149598'
)

package() {
  local root="${srcdir}/studio"

  install -Dm755 "${root}/bin/studio" "${pkgdir}/usr/bin/studio"
  ln -s studio "${pkgdir}/usr/bin/vlang-science-studio"

  if [[ -f "${root}/share/applications/studio.desktop" ]]; then
    install -Dm644 "${root}/share/applications/studio.desktop" \
      "${pkgdir}/usr/share/applications/vlang-science-studio.desktop"
    sed -i \
      -e 's|^Name=studio$|Name=Vlang Science Studio|' \
      -e 's|^Exec=studio$|Exec=vlang-science-studio|' \
      "${pkgdir}/usr/share/applications/vlang-science-studio.desktop"
  fi

  if [[ -d "${root}/share/icons" ]]; then
    install -dm755 "${pkgdir}/usr/share/icons"
    cp -a "${root}/share/icons/." "${pkgdir}/usr/share/icons/"
  fi

  if [[ -d "${root}/share/studio" ]]; then
    install -dm755 "${pkgdir}/usr/share/studio"
    cp -a "${root}/share/studio/." "${pkgdir}/usr/share/studio/"
  fi

  install -Dm644 "${srcdir}/vlang-science-studio-${pkgver}-LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
