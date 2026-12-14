# Maintainer: Artyom Ivanov <zuodleq at gmail dot com>

pkgname=matterleast
pkgver=3.1.1
pkgrel=1
pkgdesc='Native Qt desktop client for Mattermost'
arch=('x86_64')
url='https://github.com/Ri0n/matterleast'
license=('LGPL-3.0-or-later AND GPL-2.0-or-later AND MIT AND Apache-2.0')
depends=(
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libstdc++'
    'qt6-base'
    'qt6-svg'
    'qt6-websockets'
    'qt6-multimedia'
    'qtkeychain-qt6>=0.13.0'
    'qca-qt6>=2.3.4'
    'openssl' # QCA OpenSSL provider used by the encrypted local cache.
    'hunspell'
    'libx11'
    'libxss'
)
makedepends=('cmake' 'ninja' 'qt6-tools')
optdepends=('hunspell-en_us: English spelling dictionary')
conflicts=('mattermost-qt')

# Upstream release v3.1.1 and the Qite revision pinned in its CMakeLists.txt.
_commit=3b6f29cbaaed4e9a479ebee5555e4734f1fac8c2
_qite_commit=86a64536279f9463961e43129a57c4f7fa5c76ea
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz"
    "qite-$_qite_commit.tar.gz::https://github.com/Ri0n/qite/archive/$_qite_commit.tar.gz"
)
sha256sums=(
    '4d3796cb86e3f93b6fa8fedca483932065dc2cd5ae9fbc4aaa51babf99725f2c'
    '53ff013e995a26e286f5e2316c0d4d8a55caf186b3a5fa909444677eaf04cff5'
)

build() {
    cmake -S "$srcdir/$pkgname-$_commit" -B "$srcdir/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DMATTERLEAST_VERSION="$pkgver" \
        -DQT_6=ON \
        -DBUILD_MULTIMEDIA=ON \
        -DMATTERLEAST_USE_KEYCHAIN=ON \
        -DMATTERLEAST_REQUIRE_SYSTEM_KEYCHAIN=ON \
        -DMATTERLEAST_BUNDLED_QCA=OFF \
        -DMATTERLEAST_ENABLE_UPDATE_CHECKS=OFF \
        -DMATTERLEAST_BUILD_CALLS_GSTREAMER=OFF \
        -DBUILD_TESTING=OFF \
        -DFETCHCONTENT_SOURCE_DIR_MATTERLEAST_QITE="$srcdir/qite-$_qite_commit" \
        -DFETCHCONTENT_FULLY_DISCONNECTED=ON
    cmake --build "$srcdir/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"

    local license_dir="$pkgdir/usr/share/licenses/$pkgname"
    cd "$srcdir/$pkgname-$_commit"
    install -Dm644 COPYING "$license_dir/COPYING"
    install -Dm644 COPYING.LESSER "$license_dir/COPYING.LESSER"
    install -Dm644 LICENSES/MIT.txt "$license_dir/MatterLeast-MIT.txt"
    install -Dm644 sources/settings-form/LICENSE "$license_dir/settings-form-LICENSE"
    install -Dm644 third_party/QSourceHighlite/LICENSE "$license_dir/QSourceHighlite-LICENSE"
    install -Dm644 img/LICENSE.compass-icons "$license_dir/compass-icons-LICENSE"
    install -Dm644 "$srcdir/qite-$_qite_commit/LICENSE" "$license_dir/Qite-LICENSE"
    install -Dm644 "$srcdir/qite-$_qite_commit/NOTICE" "$license_dir/Qite-NOTICE"
}
