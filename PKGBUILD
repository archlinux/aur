# Contributor: Egor Vorontsov <sdoregor@sdore.me>
# Maintainer: tee < teeaur at duck dot com >

_pkgbase=spacetimedb
pkgname=(${_pkgbase}{,-cli}-bin)
pkgver=2.17.0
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
sha256sums=('bba913e09c29a50f1606d96cc83a8258bc60f040cba4bef7cc7754a4992193b8'
            'bc5673cdabd668504a1cee7bb6995a49eb4c2f7314fc18830d3d368a0c6bcc16'
            '2a31e8040c5177900122e8aeacb333742676b5e8f05046b53dc1f8f7ff62de60')
sha256sums_x86_64=('bd64808faf487aa0deeb7a667ae154ae8f370f09739aec8c922f40faf4ff4cc2')
sha256sums_aarch64=('477d3f29855fc4d8c7f2a9e01fef5e48f7ee2ba1a03b194113c1192767d33735')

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
