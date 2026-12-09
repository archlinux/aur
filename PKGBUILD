# Maintainer: Dan Milne <d@nmilne.com>

pkgname=tuber-bin
_pkgname=tuber
pkgver=0.19.0
pkgrel=1
pkgdesc="A fast job queue server with unique jobs, concurrency controls, and job group pipelines (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/tuberq/tuber"
license=('MIT' 'BUSL-1.1')
depends=('glibc' 'gcc-libs')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=('etc/tuber/tuber.env')
options=('!strip' '!debug')
install=$pkgname.install

source=("$_pkgname-$pkgver-LICENSE::$url/raw/v$pkgver/LICENSE"
        "$_pkgname-$pkgver-ee-LICENSE::$url/raw/v$pkgver/ee/LICENSE"
        "$_pkgname.service"
        "$_pkgname.sysusers"
        "$_pkgname.env")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-aarch64-unknown-linux-gnu.tar.gz")

sha256sums=('95cc6e5a91301df6ebb9d34681f02dbefc5dd1b234ddf93f77f29f93e3be8ff4'
            '29eb21a3c2d27ea115b3b5792710f06798a4625b9a93926e2a34e41ee72df474'
            '53505fbe3d7d52c14dbef6513dcc9fe1fd3b095d65a5f995162b9ac06d7b75de'
            '4964dedd39d417f365b69c6aff72d12591e693c40f6cf9a16650cd2fef2e09df'
            '4e9a4accd93bdefe158a49d639bd2c29d8f37c0c78bc6203c4d5198a5de4376f')
sha256sums_x86_64=('0cb5e1ad53846f3c6ae6be5c739b1871473d2db61eb82b25997e03e0c9514d15')
sha256sums_aarch64=('1b168763b45e3a18c125e16e99b48cf1d2f0ab80c42ca31c6291e31f4ce016d4')

package() {
	install -Dm755 "$srcdir/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	install -Dm644 "$srcdir/$_pkgname.service" "$pkgdir/usr/lib/systemd/system/$_pkgname.service"
	install -Dm644 "$srcdir/$_pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$_pkgname.conf"
	install -Dm644 "$srcdir/$_pkgname.env" "$pkgdir/etc/tuber/tuber.env"
	install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	# The binary includes ee/ (replication), which is BUSL-1.1; LICENSE refers to it as ee/LICENSE.
	install -Dm644 "$srcdir/$_pkgname-$pkgver-ee-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/ee/LICENSE"
}
