# Maintainer: Juan Francisco Miranda <aurarchlinux.sleek355 at passfwd dot com>

pkgname=passenger-ide-bin
_pkgname=passenger-ide
pkgver=0.5.9
pkgrel=1
pkgdesc="Open-source IDE for C# and .NET, built with Avalonia"
arch=('x86_64' 'aarch64')
url="https://passenger-ide.net"
license=('MIT')
depends=(
  'dotnet-sdk'      # to build and run your projects (.NET 8 or later)
  'git'
  'libx11'
  'libice'
  'libsm'
  'fontconfig'
  'ttf-font'
)
optdepends=(
  'nodejs: TypeScript, YAML and other web file support'
  'webkit2gtk-4.1: HTML preview'
  'docker: container tools'
  'podman: container tools'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
# Self-contained ReadyToRun .NET build: must not be stripped
options=('!strip' '!debug')

_url_gh="https://github.com/Zaneris/passenger"

source_x86_64=("Passenger-linux-x64-${pkgver}.tar.gz::${_url_gh}/releases/download/v${pkgver}/Passenger-linux-x64.tar.gz")
source_aarch64=("Passenger-linux-arm64-${pkgver}.tar.gz::${_url_gh}/releases/download/v${pkgver}/Passenger-linux-arm64.tar.gz")
source=("LICENSE::https://raw.githubusercontent.com/Zaneris/passenger/v${pkgver}/LICENSE")

sha256sums=('c7951b1711cbf79cfbeac8982fcec30e9d3dffeec875f0432b719f49f2136613')
sha256sums_x86_64=('d29292cec6cf5133257dbf556e124cea184cf8a7b524b1bbe390c3f85e35b43c')
sha256sums_aarch64=('3ba1b8b87da3d3d5c146c3aec012e5cc2dfc22d6d2be40984af0d130dfca1f38')

package() {
  cd "${srcdir}/passenger"

  local _appid=io.github.zaneris.passenger
  local _dest="${pkgdir}/opt/${_pkgname}"

  # Application and launcher (no install.sh: pacman handles installation)
  install -dm755 "${_dest}"
  cp -a app passenger libraries "${_dest}/"
  chmod 755 "${_dest}/passenger"

  # Tell Passenger it is managed by a package manager so it disables
  # self-updating (it cannot write to /opt anyway).
  # Check the exact format of this file in the project's source code.
  printf 'pacman\n' > "${_dest}/app/package-manager"

  # Command on PATH
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/passenger" "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop entry, pointing at the packaged command
  sed -E \
    -e "s|^Exec=[^ ]+|Exec=${_pkgname}|" \
    -e "s|^TryExec=.*|TryExec=${_pkgname}|" \
    "${_appid}.desktop" > "${_appid}.desktop.pkg"
  install -Dm644 "${_appid}.desktop.pkg" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"

  # File types (.sln, .slnx, .csproj)
  install -Dm644 "${_appid}.xml" \
    "${pkgdir}/usr/share/mime/packages/${_appid}.xml"

  # Icons
  install -Dm644 "${_appid}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  install -Dm644 "${_appid}.png" \
    "${pkgdir}/usr/share/pixmaps/${_appid}.png"

  # License
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
