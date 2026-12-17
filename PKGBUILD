# Maintainer: Monjaris <ziyanovruzlu.750@gmail.com>
pkgname=circle-bin
pkgver=248
pkgrel=1
pkgdesc='Circle C++ compiler with novel language features (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://www.circle-lang.org/'
license=('custom')
options=('!strip' '!debug')
depends=('gcc-libs' 'zlib' 'zstd' 'libelf' 'util-linux-libs' 'gcc' 'lld')
makedepends=('curl')
provides=('circle')
conflicts=('circle')
# Upstream publishes unversioned "latest" tarballs at stable URLs (no versioned
# release assets or published checksums). Using SKIP avoids recurring checksum
# breakage on every upstream rebuild; pkgver tracks the advertised build number.
source_x86_64=("circle_linux_x86_64.tgz::https://www.circle-lang.org/download/circle_linux_x86_64.tgz")
sha256sums_x86_64=('SKIP')
source_aarch64=("circle_linux_aarch64.tgz::https://www.circle-lang.org/download/circle_linux_aarch64.tgz")
sha256sums_aarch64=('SKIP')

pkgver() {
    # Extract the advertised build number from the download page (e.g. "Build 248").
    local build=""
    if command -v curl >/dev/null 2>&1; then
        build=$(curl -fsSL "https://www.circle-lang.org/" 2>/dev/null | sed -nE 's/.*Build ([0-9]+).*/\1/p' | head -n1) || true
    fi
    printf '%s\n' "${build:-248}"
}

package() {
    install -Dm755 circle "$pkgdir/usr/bin/circle"
}
