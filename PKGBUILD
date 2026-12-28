# Maintainer: Zachary M <minein12 at protonmail dot com>

pkgname='min-ed-launcher'
pkgver=0.14.0
pkgrel=3
pkgdesc='Minimal Elite Dangerous Launcher'
url='https://github.com/rfvgyhn/min-ed-launcher'
arch=('x86_64')
license=(MIT)
options=(!strip)
install=${pkgname}.install
makedepends=(
    'dotnet-sdk-10.0-bin>=10.0.13.sdk402'
    'git'
)
depends=(
    'hicolor-icon-theme'
    'libstdc++'
)
checkdepends=(
    'desktop-file-utils'
)
source=("${pkgname}-${pkgver}::git+${url}.git#tag=v${pkgver}")
sha256sums=('1b9deab61189deee4cf2e08949000872e2113726a99b2422b47149c5228af5ed')

prepare() {
    cd "$pkgname-$pkgver"
}

build() {
    cd "$pkgname-$pkgver"

    dotnet restore -r linux-x64
    dotnet publish src/MinEdLauncher/MinEdLauncher.fsproj -r linux-x64 \
     --self-contained true --no-restore -o "build" \
     -c Release -p:PublishSingleFile=true
}

check() {
    cd "$pkgname-$pkgver"
    dotnet test
    desktop-file-validate "resources/min-ed-launcher.desktop"
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm 644 LICENSE \
        -t "$pkgdir/usr/share/licenses/$pkgname"

    install -Dm 755 build/MinEdLauncher \
        -t "$pkgdir/usr/bin"

    ln -s "./MinEdLauncher" "$pkgdir/usr/bin/minedlauncher"

    install -Dm 644 resources/min-ed-launcher.desktop \
        -t "$pkgdir/usr/share/applications"

    install -Dm 644 resources/min-ed-launcher.svg \
        -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
}
