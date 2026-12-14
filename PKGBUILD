# Maintainer: fasterinnerlooper <shafiq.jetha@outlook.com>
pkgname=mdterm
pkgver=1.6.0
pkgrel=1
pkgdesc="Render Markdown files beautifully in the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/fasterinnerlooper/mdterm"
license=('MIT')
depends=('dotnet-runtime-9.0')
makedepends=('dotnet-sdk-9.0')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/fasterinnerlooper/mdterm/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4fb1ca2995e791ce12a5cfea8fbfcfd6e610ce8de452204305274884b1f567ab')

prepare() {
    cd "$pkgname-$pkgver"
    # global.json pins a 9.0.3xx SDK; Arch's source-built dotnet-sdk-9.0 is 9.0.1xx,
    # and rollForward cannot go down a feature band.
    rm -f global.json
    export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
    dotnet restore MdTerm.csproj --locked-mode
}

build() {
    cd "$pkgname-$pkgver"
    export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
    dotnet publish MdTerm.csproj -c Release --no-restore --no-self-contained \
        -p:Version="$pkgver" -o out
}

package() {
    cd "$pkgname-$pkgver"
    install -dm755 "$pkgdir/usr/lib/$pkgname" "$pkgdir/usr/bin"
    cp -a out/. "$pkgdir/usr/lib/$pkgname/"
    rm -f "$pkgdir/usr/lib/$pkgname/LICENSE" "$pkgdir/usr/lib/$pkgname/THIRD-PARTY-NOTICES.md"
    ln -s "/usr/lib/$pkgname/mdterm" "$pkgdir/usr/bin/mdterm"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD-PARTY-NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
