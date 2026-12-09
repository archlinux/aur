# Maintainer: Moabeat <moabeat@berlin.de>

pkgname=beaver-notes
pkgver=5.0.1
pkgrel=1
pkgdesc="Your Personal Note-Taking Haven for Privacy and Efficiency"
arch=('x86_64')
url="https://www.beavernotes.com/"
license=('MIT')
depends=(
    'alsa-lib'
    'cairo'
    'dbus'
    'fontconfig'
    'gdk-pixbuf2'
    'glib2'
    'gtk3'
    'hicolor-icon-theme'
    'libgcc'
    'libsoup3'
    'openssl'
    'systemd-libs'
    'webkit2gtk-4.1'
)
makedepends=('cargo' 'npm' 'yarn' 'nodejs' 'git')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Beaver-Notes/Beaver-Notes/archive/refs/tags/v$pkgver.tar.gz"
        "beaver-notes.desktop")
b2sums=('9194a008bdd96b8126e3f8bfa10ec11cfad9ed0f800d272d6933265a0c4a1a18fb897ba8a382bb31d5216af5c9c609d20c60927c80033b6a38f482cffb42d5e2'
        'f8aa4e47ede5efc642c97fb30dd483c9e120b58f05964711c0c2bce831c90e0129f5c0ec544a47bcd769159eb1dadd79ccfe34311436e56208ac2af4567cab51')

prepare() {
    cd "Beaver-Notes-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    yarn install --frozen-lockfile
    cargo fetch --locked --manifest-path src-tauri/Cargo.toml \
        --target "$(rustc --print host-tuple)"
}

build() {
    cd "Beaver-Notes-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
	yarn build --no-bundle
}

package() {
	cd "Beaver-Notes-$pkgver"

    install -Dm 755 src-tauri/target/release/beaver-notes "$pkgdir"/usr/bin/beaver-notes
	install -Dm 644 ../beaver-notes.desktop "$pkgdir"/usr/share/applications/beaver-notes.desktop
    install -Dm644 "buildResources/icon.png" \
      		"$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
	install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
