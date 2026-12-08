# Maintainer: Vendetta1871
pkgname=skvirt
pkgver=0.4.0
pkgrel=1
pkgdesc="Touch-driven on-screen keyboard for fcitx5 on KWin (Wayland)"
arch=('x86_64')
url="https://github.com/Vendetta1871/skvirt"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-multimedia' 'layer-shell-qt' 'fcitx5'
         'libime' 'hunspell' 'vosk-api'
         'kconfig' 'kcoreaddons' 'ki18n' 'kcmutils' 'kirigami')
makedepends=('cmake' 'pkgconf')
optdepends=('hunspell-en_us: English word suggestions'
            'hunspell-ru: Russian word suggestions'
            'fcitx5-commit>=0.2.0: live dictation shown in the field while speaking')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7b72ac9fca24bbbc5f346a52a21fde68dfd8fc4a9559c41b5f08f56403b2aaec')

build() {
    cmake -B build -S "$pkgname-$pkgver" -DCMAKE_BUILD_TYPE=Release
    cmake --build build
}

package() {
    install -Dm755 build/skvirt "$pkgdir/usr/bin/skvirt"

    # System Settings module (KCM)
    install -Dm755 build/bin/plasma/kcms/systemsettings/kcm_skvirt.so \
        "$pkgdir/usr/lib/qt6/plugins/plasma/kcms/systemsettings/kcm_skvirt.so"

    sed 's|^Exec=.*|Exec=skvirt|' "$pkgname-$pkgver/skvirt.desktop" \
        > skvirt-packaged.desktop
    install -Dm644 skvirt-packaged.desktop \
        "$pkgdir/usr/share/applications/skvirt.desktop"

    install -Dm644 "$pkgname-$pkgver/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
