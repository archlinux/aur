# Maintainer: yahvk <aur@yahvk.moe>

_pkgname=dmrun-client
pkgname="${_pkgname}-bin"
pkgver=0.1.74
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
  'zlib'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux-x86_64.tar.gz::https://dmrun.org/releases/v${pkgver}/dmrun-client-linux-x86_64.tar.gz"
  "${pkgname}-LICENSE::https://raw.githubusercontent.com/sernseek/dmrun/refs/tags/v${pkgver}/LICENSE"
)
b2sums=('2aa0843a6a232b36d617a30d9da6c4013c4fcfeb74cd84e9e6e72992f2c7622529aca080fc1ea2d06b0a6e682d63067523a9712ab23154ae540444e617dd9960'
        '1333f3eae7948e6c8d919b28302d7de814a70f640bafaa9210f54c7ed29abbcc57a4b6b3689ae3202d7095bc873c9c3ed8c19b5be7a7e6efd911b108765d2248')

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
