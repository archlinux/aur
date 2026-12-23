pkgname=libude
pkgver="0.3.0"
pkgrel=1
pkgdesc="UDE creates virtual switches applications can transmit ethernet frames over"
arch=('x86_64')
url="https://fossil.chungy.name/ude"
license=('ISC')
depends=('vde2')
source=("${url}/tarball/version-${pkgver}/ude-${pkgver}.tar.gz"
        doc-lto.patch)
b2sums=('40d2da50e3c80e9189e5f1f550cc0b89bd2cb3e421ce07251a692f13b7e0f0fb3a52a589be714e2eeb9c658ffaf45220c0fbe47ae7070d9a74300b39e3f1aa29'
        '9ed23c23495edcff82a45b971d245ed9b4877eaaf4f7b24347ddb257ed58f9379b4c83e05b7b54a1a29a5783c5c411e94e8b6974e375b8db675639c847a99743')

prepare() {
	cd "ude-$pkgver"
	patch -p0 -i ../doc-lto.patch
}

build() {
	cd "ude-$pkgver"
	./configure --prefix=/usr
	make
}

check() {
	cd "ude-$pkgver"
	make -k check
}

package() {
	cd "ude-$pkgver"
	make DESTDIR="$pkgdir/" install
}
