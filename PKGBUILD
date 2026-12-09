# Maintainer: Rubin Simons <me@rubin55.org>

_sdk=10.0
pkgname='dev-proxy'
pkgver=4.1.0
_pkgver="${pkgver//_/-}"
pkgrel=1
pkgdesc="Simulate API failures, throttling, and chaos, all from your command line"
arch=('x86_64')
url="https://github.com/dotnet/dev-proxy"
license=('MIT')
depends=("dotnet-runtime-${_sdk}" "aspnet-runtime-${_sdk}" 'gcc-libs' 'glibc')
makedepends=("dotnet-sdk-${_sdk}")
conflicts=('dev-proxy-bin')
source=("${pkgname}-${_pkgver}.tar.gz::${url}/archive/refs/tags/v${_pkgver}.tar.gz"
        'net10-compat.cs')
sha256sums=('3ce7408d71f9de2cb0c25541477c8cfd9829b207cd37c64beb14ff8ae20a3fac'
            '6595ac792f8a0d7332d9c3e92f7142ec8dc3c4012ae98d0f9f4674cedcba8d81')

_dotnet_env() {
    export DOTNET_CLI_TELEMETRY_OPTOUT=1
    export DOTNET_NOLOGO=1
    export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
    export DOTNET_CLI_HOME="${srcdir}/.dotnet-home"
    export NUGET_PACKAGES="${srcdir}/.nuget"
}

prepare() {
    cd "${pkgname}-${_pkgver}"

    # Build on .NET 10 until Arch ships .NET 11; remove after.
    sed -i 's/net11\.0/net10.0/; s/Version="11\.0\.0"/Version="10.0.15"/' \
        DevProxy{,.Plugins,.Proxy.Kestrel}/*.csproj
    sed -i 's/<TargetFrameworks>net10\.0;net11\.0</<TargetFramework>net10.0</; s/<\/TargetFrameworks>/<\/TargetFramework>/' \
        DevProxy.Abstractions/DevProxy.Abstractions.csproj
    for _dir in DevProxy DevProxy.Plugins DevProxy.Proxy.Kestrel; do
        cp ../net10-compat.cs "${_dir}/"
    done
}

build() {
    cd "${pkgname}-${_pkgver}"
    _dotnet_env

    dotnet publish ./DevProxy/DevProxy.csproj \
        --configuration Release \
        --runtime linux-x64 \
        --self-contained false \
        -p:PublishSingleFile=false \
        -p:InformationalVersion="${_pkgver}" \
        -p:ContinuousIntegrationBuild=true \
        --output "${srcdir}/publish"

    dotnet build ./DevProxy.Plugins/DevProxy.Plugins.csproj \
        --configuration Release \
        --runtime linux-x64 \
        --no-self-contained \
        -p:InformationalVersion="${_pkgver}" \
        -p:ContinuousIntegrationBuild=true

    cp -r ./DevProxy/bin/Release/net10.0/linux-x64/plugins "${srcdir}/publish/"

    # Same cleanup the upstream release pipeline does.
    find "${srcdir}/publish" \
        \( -name '*.deps.json' -o -name '*.staticwebassets.endpoints.json' \
        -o -name 'web.config' \) -delete
}

check() {
    cd "${pkgname}-${_pkgver}"
    _dotnet_env

    # Upstream has no test suite yet, so only smoke test the built executable.
    "${srcdir}/publish/devproxy" --version
}

package() {
    cd "${pkgname}-${_pkgver}"

    install -d "${pkgdir}/usr/lib/${pkgname}"
    cp -r --no-preserve=ownership "${srcdir}/publish/." "${pkgdir}/usr/lib/${pkgname}/"
    chmod 755 "${pkgdir}/usr/lib/${pkgname}/devproxy" \
              "${pkgdir}/usr/lib/${pkgname}"/*.sh

    install -d "${pkgdir}/usr/bin"
    ln -s "/usr/lib/${pkgname}/devproxy" "${pkgdir}/usr/bin/devproxy"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
