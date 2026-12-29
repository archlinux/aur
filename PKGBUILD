# Maintainer: Nocifer <apmichalopoulos at gmail dot com>
# Contributor: eduardosm

pkgname=subtitleedit
pkgver=5.5.0
pkgrel=2
pkgdesc='An advanced subtitle editor and converter'
arch=('x86_64' 'aarch64')
url='https://www.nikse.dk/subtitleedit'
license=('MIT')
makedepends=('dotnet-sdk-10.0')
optdepends=('ffmpeg: video support & waveform extraction'
            'mpv: video support'
            'libvlc: video support')
conflicts=('libHarfBuzzSharp.so'
           'libSkiaSharp.so')
options=('!strip')
source=("subtitleedit-${pkgver}.tar.gz::https://github.com/SubtitleEdit/subtitleedit/archive/refs/tags/v${pkgver}.tar.gz"
        'subtitleedit.desktop'
        'subtitleedit.png')
b2sums=('d188278974df3b5c1015c31744b47483cf609ba279aa08832bd41d198a8c7ce10544cddbda1010e6ce2395963f5f7ffa4498fcaa3ff34d04823fb6599b1b8feb'
        'bbeafd804a2d0ad6de03886771ecafbf3ebaa6ad86f449f2609c413114f898370102d1303135db0e21d04ca2612d40055c8f4de2458fc4a907f709e84940133b'
        'eefd5090791d860aa17f209ccf1d277b6e394af12bce07ecdebae5782b53cd9721c6d53e8034c038c0bdce5ffd09ba0c954aa90aa9cd9fbcffc1558d1010dc26')

build() {
    cd "${pkgname}-${pkgver}"

    export DOTNET_SKIP_WORKLOAD_INTEGRITY_CHECK=1

    # Disable .NET telemetry
    export DOTNET_CLI_TELEMETRY_OPTOUT=1
    export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
    export DOTNET_NOLOGO=1

    dotnet publish src/ui/UI.csproj \
        --configuration Release \
        --os linux \
        --self-contained true \
        -p:PublishSingleFile=true \
        -p:DebugSymbols=false \
        -p:DebugType=none \
        -p:Version="${pkgver}.0" \
        -p:FileVersion="${pkgver}.0" \
        -p:InformationalVersion="${pkgver}" \
        -o build

    dotnet publish src/seconv/SeConv.csproj \
        --configuration Release \
        --os linux \
        --self-contained true \
        -p:PublishSingleFile=true \
        -p:Version="${pkgver}.0" \
        -p:FileVersion="${pkgver}.0" \
        -p:InformationalVersion="${pkgver}" \
        -o build
}

package() {
    install -Dm644 -t "${pkgdir}"/usr/share/applications subtitleedit.desktop
    install -Dm644 -t "${pkgdir}"/usr/share/pixmaps subtitleedit.png

    cd "${pkgname}-${pkgver}"

    install -Dm644 -t "${pkgdir}"/usr/share/licenses/subtitleedit LICENSE

    cd build

    install -Dm755 SubtitleEdit "${pkgdir}"/usr/bin/subtitleedit
    install -Dm755 -t "${pkgdir}"/usr/bin seconv
    install -Dm755 -t "${pkgdir}"/usr/lib libHarfBuzzSharp.so libSkiaSharp.so
}
