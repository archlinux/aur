# Maintainer: Sasha Marie te Rehorst <sasha.marieterehorst@gmail.com>
pkgname=opencode-rune-git
pkgver=0.0.0.dev.r4959.g7f54fd8
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (dev branch)'
arch=('x86_64')
url='https://github.com/anomalyco/opencode'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
optdepends=('wl-clipboard: clipboard support on Wayland'
            'xclip: clipboard support on X11')
makedepends=('git' 'rust' 'clang' 'cmake' 'nasm' 'pkgconf' 'wayland-protocols')
provides=('opencode-rune')
conflicts=('opencode-rune-bin')
options=('!debug' '!lto') # LTO breaks ring's link
source=("opencode::git+https://github.com/anomalyco/opencode.git#branch=dev"
        'opencode-rune.desktop'
        'opencode-rune.apparmor')
sha256sums=('SKIP'
            '3b86d38cb23717f7e617aab66bb77fbef4041001b66320fc79e87eed76d90825'
            '9989092e81835215a7bb9ed1a000c7e634869a8498504f8e8e39b636101d8027')

pkgver() {
    cd opencode
    printf '0.0.0.dev.r%s.g%s' \
        "$(git rev-list --count HEAD -- packages/desktop)" \
        "$(git rev-parse --short=7 "$(git log -1 --format=%H HEAD -- packages/desktop)")"
}

build() {
    cd opencode

    local _version="0.0.0-dev-$(git rev-list --count HEAD -- packages/desktop)"
    export OPENCODE_RUNE_VERSION="$_version"
    export OPENCODE_RUNE_BUILD_CHANNEL='local'

    cd packages/desktop
    apps/desktop/scripts/set-crate-version.sh "$PWD" "$_version"
    cargo build --locked -p opencode-desktop --profile release-quick
}

package() {
    cd opencode/packages/desktop

    install -Dm755 target/release-quick/opencode-desktop "$pkgdir/usr/bin/opencode-rune"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/doc/opencode-rune/THIRD_PARTY_NOTICES.md"
    install -Dm644 "$srcdir/opencode-rune.desktop" "$pkgdir/usr/share/applications/opencode-rune.desktop"
    install -Dm644 "$srcdir/opencode-rune.apparmor" "$pkgdir/usr/share/opencode-rune/apparmor-profile"

    local size
    for size in 16 22 24 32 48 64 128 256; do
        install -Dm644 "apps/desktop/assets/icon/linux/${size}.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/opencode-rune.png"
    done
    install -Dm644 apps/desktop/assets/icon/art-512.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/opencode-rune.png"
}
