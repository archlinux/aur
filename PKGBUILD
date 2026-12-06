# Maintainer: SCDevel <root@scdevel.net>

pkgname=americas-launcher-git
_pkgname=americas-launcher
pkgver=2.3.0.r43.g6432de4
pkgrel=1
pkgdesc="Launcher that sets up, updates, builds and launches Xbox Series X|S (GDK) compatibility runners (native Linux build)"
arch=('x86_64')
url="https://github.com/isaac-btw/AmericasLauncher-linux"
license=('GPL-3.0-only')
depends=('dotnet-runtime>=10.0' 'fontconfig' 'libx11' 'libice' 'libsm' 'git')
makedepends=('dotnet-sdk>=10.0' 'git')
optdepends=('rust: build source-based runners'
            'distrobox: Linux - Bazzite runner bridge script')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-bin")
options=('!strip' '!debug')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  local _ver
  _ver=$(sed -n 's|.*<Version>\([^<]*\)</Version>.*|\1|p' src/AmericasLauncher/AmericasLauncher.csproj | head -n1)
  printf "%s.r%s.g%s" "${_ver}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${_pkgname}"
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_NOLOGO=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  export NUGET_PACKAGES="${srcdir}/nuget"

  dotnet publish src/AmericasLauncher.Linux/AmericasLauncher.Linux.csproj \
    -c Release \
    -r linux-x64 \
    --self-contained false \
    -p:DebugType=none \
    -p:UseAppHost=true \
    -o "${srcdir}/publish"
}

package() {
  cd "${_pkgname}"

  install -dm755 "${pkgdir}/usr/lib/${_pkgname}"
  cp -a "${srcdir}/publish/." "${pkgdir}/usr/lib/${_pkgname}/"

  # Launch through the system dotnet host so the Arch runtime is always found.
  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/${_pkgname}" <<EOF
#!/bin/sh
exec /usr/bin/dotnet /usr/lib/${_pkgname}/AmericasLauncher.dll "\$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/${_pkgname}"
  ln -s "${_pkgname}" "${pkgdir}/usr/bin/AmericasLauncher"

  install -Dm644 packaging/linux/americas-launcher.desktop \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  sed -i "s|^Exec=.*|Exec=${_pkgname}|" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 src/AmericasLauncher/assets/logo.png \
    "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"

  install -Dm755 linux/americas-bridge.sh "${pkgdir}/usr/share/${_pkgname}/americas-bridge.sh"
  install -Dm644 linux/README-linux.md "${pkgdir}/usr/share/doc/${_pkgname}/README-linux.md"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
