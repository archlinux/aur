# Maintainer: Caleb Maclennan <caleb@alerque.com>

pkgname=gitunia
pkgver=0.28.4
pkgrel=1
pkgdesc='A keyboard-first terminal Git client'
arch=(x86_64 aarch64)
url="https://github.com/Aleksanderis/$pkgname"
license=(MIT)
depends=(gcc-libs
         git
         zlib)
makedepends=(clang
             dotnet-sdk
             zlib)
options=(!strip)
_archive="${pkgname^}-$pkgver"
source=("$url/archive/v$pkgver/$_archive.tar.gz")
sha256sums=('ba71a9f3ca088da8e7e3ea8bab2bf15f9081e31748928b11cc0a02a3cf271bb6')

_dotnet_rid() {
	case "$CARCH" in
		x86_64) echo "linux-x64" ;;
		aarch64) echo "linux-arm64" ;;
	esac
}

prepare() {
	cd "$_archive"
	rm -f global.json
	export DOTNET_CLI_TELEMETRY_OPTOUT=1
	export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
	export DOTNET_NOLOGO=1
	dotnet restore src/Gitunia.Tui/Gitunia.Tui.csproj \
		--runtime "$(_dotnet_rid)" \
		--packages "$srcdir/nuget"
}

build() {
	cd "$_archive"
	export DOTNET_CLI_TELEMETRY_OPTOUT=1
	export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
	export DOTNET_NOLOGO=1
	dotnet publish src/Gitunia.Tui/Gitunia.Tui.csproj \
		--configuration Release \
		--runtime "$(_dotnet_rid)" \
		--no-restore \
		--packages "$srcdir/nuget" \
		--output build \
		-p:PublishAot=true \
		-p:DebugSymbols=false \
		-p:DebugType=none \
		-p:TreatWarningsAsErrors=false \
		-p:EnforceCodeStyleInBuild=false
}

package() {
	cd "$_archive"
	install -Dm755 -t "$pkgdir/usr/bin/" build/gitunia
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
