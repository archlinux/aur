# Maintainer: Artyom Ivanov <zuodleq at gmail dot com>

pkgname=matterleast
pkgver=3.2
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

# Upstream release v3.2 and the Qite revision pinned in its CMakeLists.txt.
_commit=d95cec87f2f6cf84b88176d5759922b6686563a0
_qite_commit=c79521f55c73e4bc93b3ad5e55a73fd94307776e
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz"
    "qite-$_qite_commit.tar.gz::https://github.com/Ri0n/qite/archive/$_qite_commit.tar.gz"
)
sha256sums=(
    'ff193b7d93c82068eae58d95f2e5ed40005cd928ac28661edf40032e47408668'
    'd5192ecfb01f455fce8026d84f37c5e28fe2e3a275589338dd7381e95eeadb88'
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
