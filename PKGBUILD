# Maintainer:  Rubin Simons <me@rubin55.org>

_sdk=11.0
pkgname=pupdate
pkgver=5.12.2
pkgrel=2
pkgdesc="Pupdate, a thing for updating your Analogue Pocket"
arch=('x86_64')
url="https://mattpannella.github.io/pupdate"
_url="https://github.com/mattpannella/pupdate"
license=('MIT')
depends=("dotnet-runtime-${_sdk}" 'gcc-libs' 'glibc')
makedepends=("dotnet-sdk-${_sdk}")
conflicts=('pupdate-bin')
source=("${pkgname}-${pkgver}.tar.gz::${_url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('c872764bd415a2ad94e37d65a1109becfc9713133e2787484f45be1c6436b85c')

_dotnet_env() {
    export DOTNET_CLI_TELEMETRY_OPTOUT=1
    export DOTNET_NOLOGO=1
    export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
    export DOTNET_CLI_HOME="${srcdir}/.dotnet-home"
    export NUGET_PACKAGES="${srcdir}/.nuget"
}

prepare() {
    cd "${pkgname}-${pkgver}"
    # Retarget from .NET 10 to the packaged SDK version.
    sed -i "s/>net10\.0</>net${_sdk}</" pupdate.csproj tests/pupdate.Tests/pupdate.Tests.csproj
}

build() {
    cd "${pkgname}-${pkgver}"
    _dotnet_env

    dotnet publish pupdate.csproj \
        --configuration Release \
        --runtime linux-x64 \
        --self-contained false \
        -p:PublishSingleFile=false \
        -p:Version="${pkgver}" \
        --output "${srcdir}/publish"
}

check() {
    cd "${pkgname}-${pkgver}"
    _dotnet_env

    dotnet test tests/pupdate.Tests/pupdate.Tests.csproj --configuration Release
}

package() {
    cd "${pkgname}-${pkgver}"

    install -d "${pkgdir}/usr/lib/${pkgname}"
    cp -r --no-preserve=ownership "${srcdir}/publish/." "${pkgdir}/usr/lib/${pkgname}/"
    chmod 755 "${pkgdir}/usr/lib/${pkgname}/${pkgname}"

    install -d "${pkgdir}/usr/bin"
    ln -s "/usr/lib/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 CLI.md "${pkgdir}/usr/share/doc/${pkgname}/CLI.md"
    install -Dm644 MENU.md "${pkgdir}/usr/share/doc/${pkgname}/MENU.md"
}
