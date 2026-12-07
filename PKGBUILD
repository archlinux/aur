# Maintainer: Cassidy Marble <cassidy at marble dot sh>
# shellcheck disable=SC2034,SC2154
pkgname=lattice-ircd-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Post-quantum IRC server with mandatory ML-DSA mutual TLS (prebuilt)"
url="https://github.com/Mosaic-Software-SpA/lattice-ircd"
arch=('x86_64')
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'openssl')
provides=('lattice-ircd')
conflicts=('lattice-ircd')
install="$pkgname.install"
# Install the published payload bit-for-bit: stripping would break the
# SHA256SUMS shipped in the tarball, and a debug package is meaningless for
# binaries built in a separate release job.
options=('!strip' '!debug')

# The aur-bin GitHub workflow keeps this owner in sync with the repository
# and recalculates the payload checksum from the release asset before makepkg
# runs. The committed values match the current 0.1.3 release so the recipe can
# be uploaded to the AUR as-is.
_github_repo=Mosaic-Software-SpA/lattice-ircd

source=("lattice-ircd-$pkgver-$CARCH.tar.gz::https://github.com/$_github_repo/releases/download/v$pkgver/lattice-ircd-$pkgver-$CARCH.tar.gz"
        "lattice-ircd.service"
        "lattice-ircd.sysusers")
sha256sums=('b271364dffa972380f4afb9ed1b0481703ad525190c524bcf651d9ed10f90822'
            'e6f0f9a0e59191dcfa96b1aa9c6865fe93a2842d698021a72aedcc41d3b239a5'
            'fc24b933e5d26343405362c677bc82cb24ee5568a8b92727a06a68092429f95c')

check() {
    cd "$srcdir/lattice-ircd-$pkgver-$CARCH" || return 1
    ./usr/bin/lattice-ircd --version
    ./usr/bin/lattice-ircd-cert --version
    if ldd ./usr/bin/lattice-ircd | grep -q 'not found'; then
        echo "prebuilt binary has unresolved shared libraries" >&2
        return 1
    fi
}

package() {
    cd "$srcdir" || return 1
    local payload="lattice-ircd-$pkgver-$CARCH"

    test -x "$payload/usr/bin/lattice-ircd" || return 1
    test -x "$payload/usr/bin/lattice-ircd-cert" || return 1

    cp -a "$payload/usr" "$pkgdir/"
    cp -a "$payload/etc" "$pkgdir/"

    install -Dm644 "$srcdir/lattice-ircd.service" \
        "$pkgdir/usr/lib/systemd/system/lattice-ircd.service"
    install -Dm644 "$srcdir/lattice-ircd.sysusers" \
        "$pkgdir/usr/lib/sysusers.d/lattice-ircd.conf"
}
