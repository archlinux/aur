# Contributor: Egor Vorontsov <sdoregor@sdore.me>
# Maintainer: tee < teeaur at duck dot com >

_pkgbase=spacetimedb
pkgname=(${_pkgbase}{,-cli}-bin)
pkgver=2.19.0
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
sha256sums=('a9e87e4e8546e45169d282976a1e2a92f9704de27bd2dd1082abafbda8e8b503'
            'bc5673cdabd668504a1cee7bb6995a49eb4c2f7314fc18830d3d368a0c6bcc16'
            '2a31e8040c5177900122e8aeacb333742676b5e8f05046b53dc1f8f7ff62de60')
sha256sums_x86_64=('11d3974a5c95ba54788fb905a82df3d3a210a55c9e5c7f6c6444c757007fcb77')
sha256sums_aarch64=('b1d41c6cfb0f58f47d0f080615f0ebea76a082641e84806065413057e6785c67')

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
