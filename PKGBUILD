# Maintainer: Oliver Schantz (frequency403)

pkgname=license-me-gui-git
pkgver=0.9.0 # x-release-please-version
pkgrel=1
pkgdesc="Finds Git repositories without license or README and adds both (GUI, built from the latest source)"
arch=('x86_64')
url="https://frequency403.github.io/LicenseMe/"
license=('MIT')
# The X11 libraries and fontconfig are loaded at run time, so namcap does not find them.
depends=('fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'icu' 'krb5' 'libice' 'libsm' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr' 'openssl')
# Every .NET SDK from version 11 can build the application, see global.json.
makedepends=('git' 'dotnet-sdk>=11.0')
provides=("license-me-gui=${pkgver}")
conflicts=('license-me-gui')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

source=('LicenseMe::git+https://github.com/frequency403/LicenseMe.git#branch=main')
sha256sums=('SKIP')

pkgver() {
  cd LicenseMe
  printf '%s.%s+%s' \
    "$(dotnet msbuild LicenseMe.Avalonia -nologo -getProperty:VersionPrefix)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd LicenseMe
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet restore LicenseMe.Avalonia --runtime linux-x64
}

build() {
  cd LicenseMe
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet publish LicenseMe.Avalonia \
    --configuration Release \
    --runtime linux-x64 \
    --no-restore \
    --output publish \
    -p:DebugType=none \
    -p:InformationalVersion="${pkgver}"
}

package() {
  cd LicenseMe
  install -Dm755 publish/LicenseMeGui "${pkgdir}/usr/bin/license-me-gui"
  install -Dm644 aur/license-me-gui.desktop "${pkgdir}/usr/share/applications/io.github.frequency403.LicenseMe.desktop"
  install -Dm644 packaging/icons/licenseme.256x256.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/io.github.frequency403.LicenseMe.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
