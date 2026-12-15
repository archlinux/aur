# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=swarm-bee-bin
pkgver=2.8.4
pkgrel=1
pkgdesc='Swarm client implemented in Go, basic building block for Swarm Network'
arch=(x86_64 i686 armv7h aarch64)
url='https://github.com/ethersphere/bee'
license=(BSD-3-Clause)
depends=(bash)
optdepends=('swarm-bee-clef: external signer for bee')
provides=(swarm-bee)
conflicts=(swarm-bee)
backup=(etc/bee/bee.yaml)
install=bee.install
source=(LICENSE-BSD3 bee.sysusers bee.tmpfiles)
source_x86_64=("$pkgname-$pkgver-x86_64.deb::$url/releases/download/v$pkgver/bee_${pkgver}_amd64.deb")
source_i686=("$pkgname-$pkgver-i686.deb::$url/releases/download/v$pkgver/bee_${pkgver}_386.deb")
source_armv7h=("$pkgname-$pkgver-armv7h.deb::$url/releases/download/v$pkgver/bee_${pkgver}_armhf.deb")
source_aarch64=("$pkgname-$pkgver-aarch64.deb::$url/releases/download/v$pkgver/bee_${pkgver}_arm64.deb")
sha256sums=('be2cfae74a424aa5e5c82480bc91483ddecac4b8b319fd16fa556940ffefce6e'
            '36a50889de810ee1dba3fbcb5cc04942e298b8825e4e4fc4f2eabbd844b2cf39'
            '27465c707fe2600700438cb8c2c5a3b87926ab086ce2e43f72b628650c8de034')
sha256sums_x86_64=('cee31e5861f5de71914f78335bb1b8401861fed4e5a78ad7416af922b7e8fdfa')
sha256sums_i686=('5deda9d837eb7c16a41e330a0c8d5a85a2c15de23c338a70ea2d60d07e26816d')
sha256sums_armv7h=('6d6ed1d4eb3aa3a2892fa93eb273d7069a5384a864101339d2c92bbe0cf9c96e')
sha256sums_aarch64=('35de5696636ed6bae415e99195d406b06608d439b325786a17bdc837d89b5126')

prepare() {
    bsdtar -xf data.tar.gz
}

package() {
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 etc/default/bee -t "$pkgdir/etc/default"
    install -Dm644 etc/bee/bee.yaml -t "$pkgdir/etc/bee"
    install -Dm644 lib/systemd/system/bee.service -t "$pkgdir/usr/lib/systemd/system"
    install -Dm644 bee.sysusers "$pkgdir/usr/lib/sysusers.d/bee.conf"
    install -Dm644 bee.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/bee.conf"
    install -Dm755 usr/bin/bee{,-get-addr} -t "$pkgdir/usr/bin"
}
