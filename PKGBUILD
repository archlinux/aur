# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=localtranslate
pkgver=0.7.0
pkgrel=1
pkgdesc="Translate offline using Firefox Translation Models"
arch=('x86_64')
url="https://github.com/terslang/LocalTranslate"
license=('GPL-3.0-only')
depends=('kotki' 'mecab' 'mecab-ipadic' 'icu' 'qt6-declarative' 'qt6-base' 'localtranslate-models-base')
makedepends=('cmake' 'ninja' 'qt6-tools' 'cli11' 'rapidjson' 'intgemm' 'sentencepiece-browsermt' 'marian-lite' 'yaml-cpp')
source=("$pkgname-$pkgver.tar.gz::https://github.com/terslang/LocalTranslate/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f45aa9ea785d69c1189d2b6cf04b0f5a39e2a8af768b91163a7fd79b705834c3')

build() {
	cmake -S "LocalTranslate-$pkgver" -B build -G Ninja \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_CXX_STANDARD=17
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
