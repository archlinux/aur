# Maintainer: Saghm Rossi <aur@saghm.com>
pkgname=vcxproj2cmake-converter
pkgver=1.12.0
pkgrel=1
pkgdesc='Convert Visual C++ projects and solutions (.vcxproj/.sln/.slnx) to CMake'
arch=('x86_64')
url='https://github.com/chausner/vcxproj2cmake'
license=('MIT')
depends=('glibc')
# Upstream targets net10.0 and publishes with Native AOT, which needs clang as
# the native toolchain driver. The AOT runtime pack is fetched from NuGet
# during build(), so this needs network access.
makedepends=('dotnet-sdk' 'clang')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('440106c9c52dd9d30d6cb6ca7cfa68d65e3d5ca66a1c93fee33251d24e34ffa9')
build() {
  cd "$pkgname-$pkgver"
  # Keep dotnet/NuGet state out of $HOME and disable telemetry.
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_NOLOGO=1
  export DOTNET_CLI_HOME="$srcdir/dotnet-home"
  export NUGET_PACKAGES="$srcdir/nuget-packages"
  # PublishAot/PublishTrimmed are already set in the csproj.
  # DebugSymbols=false matches upstream's own publish step.
  dotnet publish vcxproj2cmake/vcxproj2cmake.csproj \
    --configuration Release \
    --runtime linux-x64 \
    -p:DebugSymbols=false \
    --output "$srcdir/publish"
}
package() {
  install -Dm755 "$srcdir/publish/vcxproj2cmake" \
    "$pkgdir/usr/bin/vcxproj2cmake"
  install -Dm644 "$pkgname-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgname-$pkgver/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
