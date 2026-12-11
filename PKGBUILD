# Maintainer: balaraz <balaraz@tuta.io>

pkgname=unity-test
pkgver=2.7.0
pkgrel=4
pkgdesc="Simple unit testing for C with fixtures extension"
arch=('x86_64')
url="https://github.com/throwtheswitch/unity"
license=('MIT')
makedepends=('cmake>=3.12')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e84eb301ca7967831e68b1728f911e87fa2d345d8ddb64f897bc2f2ee24a321c')

build() {
	CFLAGS+=" -ffat-lto-objects"
	cmake \
		-B build \
		-S "Unity-$pkgver" \
		-DCMAKE_BUILD_TYPE=None \
		-DUNITY_EXTENSION_FIXTURE=ON \
		-DCMAKE_INSTALL_PREFIX='/usr' \
		-Wno-dev
	cmake --build ./build
}

check() {
    cat > build/unity-smoke.c <<'EOF'
#include <unity.h>

void setUp(void) {}
void tearDown(void) {}

static void test_basic_assertion(void) {
    TEST_ASSERT_EQUAL_INT(42, 40 + 2);
}

int main(void) {
    UNITY_BEGIN();
    RUN_TEST(test_basic_assertion);
    return UNITY_END();
}
EOF

    cc ${CFLAGS} ${LDFLAGS} \
        -I"Unity-$pkgver/src" \
        build/unity-smoke.c \
        build/libunity.a \
        -o build/unity-smoke

    build/unity-smoke
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 "Unity-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
