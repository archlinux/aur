# Maintainer: yahvk <aur@yahvk.moe>

_pkgname=dmrun-client
pkgname="${_pkgname}-bin"
pkgver=0.1.69
pkgrel=1
pkgdesc='Modern, fast, cross-platform desktop client for Space Station 13 / DreamMaker / BYOND.'
arch=(x86_64)
url='https://dmrun.spacestation14cn.com/'
license=(MIT)
depends=(
  'alsa-lib'
  'bash'
  'cairo'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'webkit2gtk-4.1'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux-x86_64.tar.gz::https://dmrun.spacestation14cn.com/releases/v${pkgver}/dmrun-client-linux-x86_64.tar.gz"
  "${pkgname}-LICENSE::https://raw.githubusercontent.com/sernseek/dmrun/refs/tags/v${pkgver}/LICENSE"
)
b2sums=(
  'c1735fed8c8d90946195ed09941a6d9413335f075b475304aae4e137ee4a84a9b22dfb68ab5d63d4f2abd19fff8447938b4b78bf62a533e996a1ee3696f4d79f'
  '1333f3eae7948e6c8d919b28302d7de814a70f640bafaa9210f54c7ed29abbcc57a4b6b3689ae3202d7095bc873c9c3ed8c19b5be7a7e6efd911b108765d2248'
)

package() {
  install -dm755 "${pkgdir}/opt/${_pkgname}"
  cp -a "${srcdir}/bin" "${srcdir}/studio" "${pkgdir}/opt/${_pkgname}/"
  install -Dm755 "${srcdir}/run-dmrun-client.sh" "${pkgdir}/opt/${_pkgname}/run-dmrun-client.sh"
  install -Dm644 "${srcdir}/manifest.json" "${pkgdir}/opt/${_pkgname}/manifest.json"
  install -Dm644 "${srcdir}/README.txt" "${pkgdir}/opt/${_pkgname}/README.txt"

  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/${_pkgname}" <<'EOF'
#!/usr/bin/env bash
exec /opt/dmrun-client/run-dmrun-client.sh "$@"
EOF

  chmod 755 "${pkgdir}/usr/bin/${_pkgname}"
  # ln -s "/opt/${_pkgname}/bin/dmrun" "${pkgdir}/usr/bin/dmrun"

  install -Dm644 "${srcdir}/share/applications/dmrun-client.desktop" \
    "${pkgdir}/usr/share/applications/dmrun-client.desktop"
  install -Dm644 "${srcdir}/share/metainfo/io.dmrun.Client.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/io.dmrun.Client.appdata.xml"

  for size in 32x32 48x48 64x64 128x128 256x256 1024x1024; do
    install -Dm644 "${srcdir}/share/icons/hicolor/${size}/apps/dmrun-client.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/dmrun-client.png"
  done

  install -Dm644 "${srcdir}/${pkgname}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
