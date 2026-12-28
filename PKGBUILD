# Maintainer: hexchain <i at hexchain dot org>

pkgname=pcm
pkgver=202604
pkgrel=1
pkgdesc="Processor Counter Monitor"
url="https://github.com/intel/pcm"
arch=('x86_64')
license=('BSD-3-Clause')
depends=('bash' 'glibc' 'libgcc' 'libstdc++' 'openssl' 'simdjson')
makedepends=('cmake' 'git')
optdepends=(
    'python: perfmon scripts'
)
options=('!debug')
source=(
    "$pkgname::git+$url#tag=$pkgver"
    "perfmon::git+https://github.com/intel/perfmon.git"
    "pugixml::git+https://github.com/zeux/pugixml.git"
    "Intel-PMT::git+https://github.com/intel/Intel-PMT.git"
)
b2sums=('e69a2f6c4325727bd9325c8af7c7b35e57ad9be9b75c42095535e22408c641f8525887a743784cc6e81b0ca1c041a6383ac584104ca3a7adffe52c77ddb83400'
        'SKIP'
        'SKIP'
        'SKIP')

prepare() {
    cd "$srcdir/$pkgname"

    git submodule init perfmon
    git submodule init src/pugixml
    git submodule init Intel-PMT
    git config submodule.perfmon.url "$srcdir/perfmon"
    git config submodule.src/pugixml.url "$srcdir/pugixml"
    git config submodule.Intel-PMT.url "$srcdir/Intel-PMT"
    git -c protocol.file.allow=always submodule update

    sed -i \
        -e 's/-D_FORTIFY_SOURCE=.//' \
        "CMakeLists.txt"

    _date="$(git log -1 --format=%ci)"
    _commit="$(git rev-parse --short HEAD)"
    echo "#define PCM_VERSION \"($_date ID=$_commit)\"" > src/version.h
}

build() {
    cd "$srcdir"

    # note: -G Ninja results in too many processes spawning near the end due to gcc lto
    cmake -B build "$pkgname" \
        -DCMAKE_INSTALL_SBINDIR=bin \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DPCM_NO_ASAN=ON \
        -DLINUX_SYSTEMD=ON
    cmake --build build
}

package() {
    cd "$srcdir"

    cmake --install build --prefix "$pkgdir/usr"

    # remove CI and unit testing scripts from vendored perfmon
    rm -rf "$pkgdir/usr/share/pcm/perfmon/scripts/"{ci,unittesting}
}
