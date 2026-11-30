# Contributor: Egor Vorontsov <sdoregor@sdore.me>
# Maintainer: tee < teeaur at duck dot com >

_pkgbase=spacetimedb
pkgname=(${_pkgbase}{,-cli}-bin)
pkgver=2.16.3
pkgrel=1
pkgdesc="A relational database and a server combined into one (binary version)"
arch=('x86_64' 'aarch64')
url="https://spacetimedb.com"
_git="https://github.com/clockworklabs/SpacetimeDB"
license=('custom:BSL')
source=("spacetime-BSL-${pkgver}.txt::${_git}/raw/v${pkgver}/LICENSE.txt"
        'spacetimedb.service'
        'spacetimedb.sysusers')
_source() { echo "spacetime-${CARCH}-${pkgver}.tar.gz::${_git}/releases/download/v${pkgver}/spacetime-${CARCH}-unknown-linux-gnu.tar.gz"; }
source_x86_64=("$(CARCH=x86_64 _source)")
source_aarch64=("$(CARCH=aarch64 _source)")
sha256sums=('d4485877e576b02a295442505bba0ab7b76aebc9e8d76b64c467ff9590e781a3'
            'bc5673cdabd668504a1cee7bb6995a49eb4c2f7314fc18830d3d368a0c6bcc16'
            '2a31e8040c5177900122e8aeacb333742676b5e8f05046b53dc1f8f7ff62de60')
sha256sums_x86_64=('e2731e956a339d01a75500b164e7922fa3dd02a7315aecd35ed22d61a13fb338')
sha256sums_aarch64=('ba955188eaa50e30bcb960f8e54b35b378e4a647994d6d17905f8f26af10fe5a')

_package() {
	install -Dm644 "spacetime-BSL-${pkgver}.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}

package_spacetimedb-bin() {
	provides=(${_pkgbase})
	conflicts=(${_pkgbase})

	_package

	install -Dm755 'spacetimedb-standalone' -t "${pkgdir}/usr/bin/"

	install -Dm644 'spacetimedb.service' -t "${pkgdir}/usr/lib/systemd/system/"
	install -Dm644 'spacetimedb.sysusers' "${pkgdir}/usr/lib/sysusers.d/spacetimedb.conf"
}

package_spacetimedb-cli-bin() {
	optdepends+=('binaryen: for wasm-opt')
	provides=(${_pkgbase}-cli)
	conflicts=(${_pkgbase}-cli)

	_package

	install -Dm755 'spacetimedb-cli' "${pkgdir}/usr/bin/spacetime"
}
