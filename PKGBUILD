# Maintainer: Juan Francisco Miranda <aurarchlinux.sleek355 at passfwd dot com>

pkgname=passenger-ide-bin
_pkgname=passenger-ide
pkgver=0.5.10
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
sha256sums_x86_64=('1660a035e5a86db9e365e33c0e27063afa6681705292611f588cec047e921818')
sha256sums_aarch64=('7dce74ed15dae7b2816ac0ea40e9b3b008dce2af2f0261af5fbb415dd2e14f48')

package() {
  cd "${srcdir}/passenger"

  local _appid=io.github.zaneris.passenger
  local _mime=application/x-dotnet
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
    -e "s|^MimeType=.*|MimeType=${_mime};|" \
    "${_appid}.desktop" > "${_appid}.desktop.pkg"
  install -Dm644 "${_appid}.desktop.pkg" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"

  # File types: a single MIME type for every extension, so that desktops list
  # one file association instead of one per extension. It replaces upstream's
  # XML: check that file for new extensions on every update.
  install -dm755 "${pkgdir}/usr/share/mime/packages"
  cat > "${pkgdir}/usr/share/mime/packages/${_appid}.xml" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="${_mime}">
    <comment>.NET solution or project</comment>
    <comment xml:lang="es">Solución o proyecto de .NET</comment>
    <sub-class-of type="text/plain"/>
    <icon name="${_appid}"/>
    <alias type="application/x-ms-sln"/>
    <alias type="application/x-ms-slnx"/>
    <alias type="application/x-ms-slnf"/>
    <alias type="application/x-ms-csproj"/>
    <glob pattern="*.sln"/>
    <glob pattern="*.slnx"/>
    <glob pattern="*.slnf"/>
    <glob pattern="*.csproj"/>
  </mime-type>
</mime-info>
EOF
  chmod 644 "${pkgdir}/usr/share/mime/packages/${_appid}.xml"

  # Icons
  local _icons="${pkgdir}/usr/share/icons/hicolor"
  install -Dm644 "${_appid}.svg" "${_icons}/scalable/apps/${_appid}.svg"
  install -Dm644 "${_appid}.png" "${_icons}/256x256/apps/${_appid}.png"

  # License
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
