# Maintainer: Sasha Marie te Rehorst <sasha.marieterehorst@gmail.com>
pkgname=opencode-desktop-git
pkgver=2.5.1.dev.r5158.ge2d0f93
pkgrel=1
pkgdesc='OpenCode desktop client (dev branch)'
arch=('x86_64')
url='https://github.com/anomalyco/opencode'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
optdepends=('wl-clipboard: clipboard support on Wayland'
            'xclip: clipboard support on X11')
makedepends=('git' 'rust' 'clang' 'cmake' 'nasm' 'pkgconf' 'wayland-protocols')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git-bin' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!debug' '!lto') # LTO breaks ring's link
source=("opencode::git+https://github.com/anomalyco/opencode.git#branch=dev"
        'opencode-desktop.desktop'
        'opencode-desktop.apparmor')
sha256sums=('SKIP'
            'e7986432c5bbd1fd5fff8664ad5d03d3204cb15f8412e0545c770aa030648b40'
            '9989092e81835215a7bb9ed1a000c7e634869a8498504f8e8e39b636101d8027')

pkgver() {
    cd opencode
    local _base
    _base=$(git describe --tags --abbrev=0 --match 'v[0-9]*.[0-9]*.[0-9]*' 2>/dev/null | sed 's/^v//' || true)
    if [ -z "$_base" ]; then _base='2.5.1'; fi
    printf '%s.dev.r%s.g%s' "$_base" \
        "$(git rev-list --count HEAD -- packages/desktop)" \
        "$(git rev-parse --short=7 "$(git log -1 --format=%H HEAD -- packages/desktop)")"
}

build() {
    cd opencode

    local _base
    _base=$(git describe --tags --abbrev=0 --match 'v[0-9]*.[0-9]*.[0-9]*' 2>/dev/null | sed 's/^v//' || true)
    if [ -z "$_base" ]; then _base='2.5.1'; fi
    local _version="${_base}-dev-$(git rev-list --count HEAD -- packages/desktop)"
    export OPENCODE_RUNE_VERSION="$_version"
    export OPENCODE_RUNE_BUILD_CHANNEL='local'

    cd packages/desktop
    apps/desktop/scripts/set-crate-version.sh "$PWD" "$_version"
    cargo build --locked -p opencode-desktop --profile release-quick
}

package() {
    cd opencode/packages/desktop

    install -Dm755 target/release-quick/opencode-desktop "$pkgdir/usr/bin/opencode-desktop"
    ln -sf opencode-desktop "$pkgdir/usr/bin/opencode-rune"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/doc/opencode-desktop/THIRD_PARTY_NOTICES.md"
    install -Dm644 "$srcdir/opencode-desktop.desktop" "$pkgdir/usr/share/applications/opencode-desktop.desktop"
    install -Dm644 "$srcdir/opencode-desktop.apparmor" "$pkgdir/usr/share/opencode-desktop/apparmor-profile"

    local size
    for size in 16 22 24 32 48 64 128 256; do
        install -Dm644 "apps/desktop/assets/icon/linux/${size}.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/opencode-desktop.png"
    done
    install -Dm644 apps/desktop/assets/icon/art-512.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/opencode-desktop.png"
}
