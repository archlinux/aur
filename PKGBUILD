# Maintainer: LogicalKarma

pkgname=snowhush-git
_pkgname=snowhush
pkgver=0.14.0.r0.g38ef298
pkgrel=1
pkgdesc="Snow on your Wayland desktop, in KDE Plasma, Hyprland, Sway or niri: it settles on windows and parts around the cursor"
arch=('x86_64' 'aarch64')
url="https://github.com/mbezruchko/Snowhush"
license=('PolyForm-Noncommercial-1.0.0')
depends=('libglvnd' 'wayland' 'libgcc' 'glibc' 'hicolor-icon-theme')
makedepends=('cargo' 'git')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-bin")
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname/linux"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_pkgname/linux"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="$srcdir/target"
    cargo build --frozen --release
}

package() {
    cd "$_pkgname"
    install -Dm755 "$srcdir/target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 linux/packaging/snowhush.desktop "$pkgdir/usr/share/applications/snowhush.desktop"
    install -Dm644 windows/assets/icon-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/snowhush.png"
    install -Dm644 site/assets/icon-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/snowhush.png"
    install -Dm644 site/assets/icon-64.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/snowhush.png"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 Resources/ThirdParty/Notices.txt "$pkgdir/usr/share/licenses/$pkgname/ThirdPartyNotices.txt"
}
