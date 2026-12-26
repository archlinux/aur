# Maintainer: BarbUk <julien.virey@gmail.com>

pkgname=rackpeek
pkgver=2.4.0
pkgrel=2
pkgdesc='CLI tool to discover, manage, and document your IT infrastructure and home lab.'
arch=(x86_64 aarch64)
url='https://github.com/Timmoth/RackPeek'
license=('AGPL-3.0-or-later')
depends=(glibc libgcc libstdc++)
makedepends=(dotnet-sdk)
options=(!strip)
source=(
  $pkgname.install
  YamlDotNet.patch
  "$pkgname-$pkgver.tar.gz::$url/archive/${url##*/}-$pkgver.tar.gz"
)
sha256sums=('14cd89ed266911aff4d52d76bb976a4cb3ad602cbbc939785a72fd3e45cd4c01'
            '14a5a5b9bdcc877c1e68a84c562a66fa80b10a038e62d6709ef9284fca85240a'
            '9b1a85f4a603545d2067fd8c13086fcdaf767426fde24b2567daad8a0a4584fd')
install=$pkgname.install

case ${CARCH} in
  x86_64) _CARCH='x64' ;;
  aarch64) _CARCH='arm64' ;;
esac

_framework='net11.0'
_runtime="linux-${_CARCH}"
_artifacts="artifacts/$pkgname-$pkgver-linux-$_CARCH"

prepare() {
  cd "${url##*/}-${url##*/}-$pkgver"
  patch -p1 < ../YamlDotNet.patch
}

build() {
  export DOTNET_CLI_TELEMETRY_OPTOUT=1

  mkdir -p artifacts

  # Build and publish Cleanuparr
  dotnet publish "${url##*/}-${url##*/}-$pkgver/${url##*/}/${url##*/}.csproj" \
    --framework ${_framework} \
    --self-contained \
    --configuration Release \
    --runtime linux-$_CARCH \
    -o "$_artifacts" \
    /p:PublishSingleFile=true /p:Version=$pkgver /p:DebugSymbols=false \
      && dotnet build-server shutdown # Build servers do not terminate automatically
}

package() {
  install -Dm755 "artifacts/$pkgname-$pkgver-linux-$_CARCH/${url##*/}" "${pkgdir}/usr/bin/$pkgname"
}
