# Maintainer: aarto <aarto@aur.archlinux.org>
pkgname=koxtoolchain
pkgver=2026.08
pkgrel=1
pkgdesc='Build script for various toolchains used by KOReader'
arch=('any')
url='https://github.com/koreader/koxtoolchain'
license=('LicenseRef-unknown')
depends=(
    'base-devel'
    'bash'
    'curl'
    'git'
    'gperf'
    'help2man'
    'unzip'
    'wget'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
b2sums=('252270e5cfba06d694fa1dbc2ba2c6a65e075a6a8cceb7f31b073acb887393e5d1a5adc62cbec2556217d475bc3d469a14da7cb1ef248b429534fdad7365e7b4')

prepare() {
    cd "$pkgname-$pkgver"

    sed -i \
        -e 's|BUILD_ROOT="${CUR_DIR}/build"|BUILD_ROOT="${XDG_CACHE_HOME:-$HOME/.cache}/koxtoolchain"|' \
        -e 's|${PWD}/refs/|/usr/lib/koxtoolchain/refs/|g' \
        gen-tc.sh

    printf '%s\n' '#!/bin/sh' \
        'exec /usr/lib/koxtoolchain/gen-tc.sh "$@"' > koxtoolchain.sh
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 gen-tc.sh -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 refs/* -t "$pkgdir/usr/lib/$pkgname/refs/"
    install -Dm755 koxtoolchain.sh "$pkgdir/usr/bin/$pkgname"
}
