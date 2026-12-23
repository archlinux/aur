# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=mdzip-cli
pkgver=2.4.0
pkgrel=1
pkgdesc='Create, extract, validate, diff and merge MDZip (.mdz) archives from the command line (mdz)'
arch=('any')
url='https://github.com/mdzip-project/mdzip-cli'
license=('Apache-2.0')
depends=('dotnet-runtime-10.0')
makedepends=('dotnet-sdk-10.0')
optdepends=('git: textconv and merge drivers for .mdz files'
            'github-cli: sign in for mdz post')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'mdz.sh')
sha256sums=('d95a11857856e9b542819c249353e22accad4d35c591635a6696a2301c0f96b9'
            'd062b7d4bd981effec2625229f64c0850f142e2c9827a4cfbda8a00de7d5a299')

_dotnet_env() {
  export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1 \
    DOTNET_CLI_HOME="$srcdir/dotnet-home" NUGET_PACKAGES="$srcdir/nuget"
}

prepare() {
  cd "$pkgname-$pkgver"
  _dotnet_env
  # Use the .NET 10 SDK even when a newer one is installed.
  printf '{"sdk":{"version":"10.0.100","rollForward":"latestFeature"}}\n' > global.json
  dotnet restore
}

build() {
  cd "$pkgname-$pkgver"
  _dotnet_env
  # Upstream ships a trimmed self-contained binary; use the system runtime.
  dotnet publish src/mdz.Cli/mdz.Cli.csproj --configuration Release \
    --no-self-contained --output publish \
    -p:PublishSingleFile=false -p:PublishTrimmed=false -p:UseAppHost=false \
    -p:DebugType=none -p:DebugSymbols=false
}

check() {
  cd "$pkgname-$pkgver"
  _dotnet_env
  dotnet test src/mdz.Tests/mdz.Tests.csproj --configuration Release
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/lib/$pkgname"
  install -m644 publish/*.dll publish/*.json "$pkgdir/usr/lib/$pkgname/"
  install -Dm755 "$srcdir/mdz.sh" "$pkgdir/usr/bin/mdz"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
