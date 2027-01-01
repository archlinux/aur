# Maintainer: Oliver Schantz (frequency403)

pkgname=openssh-gui-git
pkgver=4.0.0 # x-release-please-version
pkgrel=1
pkgdesc="SSH key manager with a GUI: keys, SSH config, known_hosts, authorized_keys and SSH agent (built from the latest source)"
arch=('x86_64')
url="https://frequency403.github.io/OpenSSH-GUI/"
license=('MIT')
# The X11 libraries and fontconfig are loaded at run time, so namcap does not find them.
depends=('fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'icu' 'krb5' 'libice' 'libsm' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr' 'openssl')
# Every .NET SDK from version 11 can build the application, see global.json.
makedepends=('git' 'dotnet-sdk>=11.0')
optdepends=('openssh: SSH agent')
provides=("openssh-gui=${pkgver}")
conflicts=('openssh-gui')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

source=('OpenSSH-GUI::git+https://github.com/frequency403/OpenSSH-GUI.git#branch=main')
sha256sums=('SKIP')

# <version>.<commits>+<hash>: do not change this scheme, because pacman would take other schemes for older versions.
pkgver() {
  cd OpenSSH-GUI
  printf '%s.%s+%s' \
    "$(dotnet msbuild OpenSSH_GUI/OpenSSH_GUI.csproj -nologo -getProperty:VersionPrefix)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd OpenSSH-GUI
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet restore OpenSSH_GUI/OpenSSH_GUI.csproj --runtime linux-x64
}

build() {
  cd OpenSSH-GUI
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet publish OpenSSH_GUI/OpenSSH_GUI.csproj \
    --configuration Release \
    --runtime linux-x64 \
    --no-restore \
    --output publish \
    -p:PublishSingleFile=true \
    -p:IncludeNativeLibrariesForSelfExtract=true \
    -p:DebugType=none \
    -p:InformationalVersion="${pkgver}"
}

package() {
  cd OpenSSH-GUI
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  local _id
  _id="$(dotnet msbuild OpenSSH_GUI/OpenSSH_GUI.csproj -nologo -getProperty:ApplicationId)"
  install -Dm755 publish/OpenSSH_GUI "${pkgdir}/usr/bin/openssh-gui"
  install -Dm644 images/openssh-gui.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openssh-gui.svg"
  install -Dm644 packaging/appicon.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/openssh-gui.png"
  install -Dm644 openssh-gui.desktop "${pkgdir}/usr/share/applications/${_id}.desktop"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
