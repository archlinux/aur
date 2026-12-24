# Maintainer: "Amhairghin" Oscar Garcia Amor (https://ogarcia.me)
# Contributor: Noah Vogt (noahvogt) <noah@noahvogt.com>

_pkgname=headlamp
pkgname=headlamp-bin
pkgver=0.47.0
pkgrel=1
pkgdesc='A Kubernetes web UI that is fully-featured, user-friendly and extensible'
arch=('x86_64' 'aarch64')
license=('Apache-2.0')
url='https://headlamp.dev/'
depends=('gtk3' 'libxss' 'nss')
provides=('headlamp')
conflicts=('headlamp')
options=('!debug' '!strip' '!emptydirs')
source=(${_pkgname}.svg::"https://raw.githubusercontent.com/kubernetes-sigs/headlamp/main/frontend/src/resources/icon-dark.svg"
        "${_pkgname}.desktop")
source_x86_64=(${_pkgname}-${pkgver}-x64.tar.gz::"https://github.com/kubernetes-sigs/headlamp/releases/download/v${pkgver}/Headlamp-${pkgver}-linux-x64.tar.gz")
source_aarch64=(${_pkgname}-${pkgver}-arm64.tar.gz::"https://github.com/kubernetes-sigs/headlamp/releases/download/v${pkgver}/Headlamp-${pkgver}-linux-arm64.tar.gz")
b2sums=('60dfacf0a97e0a642a25ca38e54a0c9448598ad0d9f40afe0966029536c40d502940068a1029463ce63df9e5216d4eba7fbd75538cedfdfd10f4014b8673a5bb'
        '775b6f07693b57548517b7e2f5cbf576daac8cc4ab744289ae2d8bb986d3609f8c5330776603fbf140a264bb31d3bba2dff3db5435aef22f9ddcabddc25c2853')
b2sums_x86_64=('3c53ec058b45e3212d250607cb78218af42885c42f3f3bda56492766f62fef12596a197379324e74d0e855f86616e67a267299b22789dd9cc245069a687b3c70')
b2sums_aarch64=('67aa4ec5b2a01411ead2dea30f60f41b5c6d66c387d1b8a0a21d078cbd83495dd51b5dce09429303b3a4aa48762b30fe9ede2fcb696b79d63a8a691449621ae3')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=x64 ;;
    aarch64) _arch=arm64 ;;
  esac

  # move the entire distribution to /usr/share
  mkdir -p "${pkgdir}"/usr/share/${_pkgname}
  mv "${srcdir}"/Headlamp-${pkgver}-linux-${_arch}/* \
    "${pkgdir}"/usr/share/${_pkgname}

  # icon
  install -Dm 644 ${_pkgname}.svg \
    "${pkgdir}"/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg

  # desktop file
  install -Dm 644 "${srcdir}"/${_pkgname}.desktop \
    "${pkgdir}"/usr/share/applications/${_pkgname}.desktop

  # symlink binary
  mkdir -p "${pkgdir}"/usr/bin
  ln -sf /usr/share/${_pkgname}/${_pkgname} \
    "${pkgdir}"/usr/bin/${_pkgname}

  # clean and fix permissions
  chmod -x "${pkgdir}"/usr/share/${_pkgname}/*.so
}
