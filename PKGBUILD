# Maintainer: Oliver Schantz (frequency403)

pkgname=license-me-cli-git
pkgver=0.9.0 # x-release-please-version
pkgrel=1
pkgdesc="Finds Git repositories without license or README and adds both (command line, built from the latest source)"
arch=('x86_64')
url="https://frequency403.github.io/LicenseMe/"
license=('MIT')
depends=('gcc-libs' 'glibc' 'icu' 'openssl')
# Every .NET SDK from version 11 can build the application, see global.json.
makedepends=('git' 'dotnet-sdk>=11.0')
provides=("license-me-cli=${pkgver}")
conflicts=('license-me-cli')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

source=('LicenseMe::git+https://github.com/frequency403/LicenseMe.git#branch=main')
sha256sums=('SKIP')

pkgver() {
  cd LicenseMe
  printf '%s.%s+%s' \
    "$(dotnet msbuild LicenseMe.Cli -nologo -getProperty:VersionPrefix)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd LicenseMe
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet restore LicenseMe.Cli --runtime linux-x64
}

build() {
  cd LicenseMe
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
  dotnet publish LicenseMe.Cli \
    --configuration Release \
    --runtime linux-x64 \
    --no-restore \
    --output publish \
    -p:DebugType=none \
    -p:InformationalVersion="${pkgver}"
}

package() {
  cd LicenseMe
  install -Dm755 publish/license-me "${pkgdir}/usr/bin/license-me"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
