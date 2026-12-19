# Maintainer: Wabuo <6383080+Wabuo@users.noreply.github.com>
# Contributor: Samuel Bachmann <samuel.bachmann@gmail.com>
pkgname=dropshade-bin
_name=dropshade
pkgver=0.16.1 # x-release-please-version
pkgrel=3
pkgdesc="A modern drop-down terminal, written in Rust and built on iced and alacritty_terminal. Uses layer-shell where available — ships a GNOME Shell extension. Global hotkey, tray icon, GPU (wgpu) or CPU (tiny-skia) rendering."
arch=('x86_64' 'aarch64')
url="https://github.com/samuelba/dropshade"
license=('MIT' 'GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
makedepends=('minisign')
optdepends=(
    'vulkan-icd-loader: GPU rendering instead of the CPU fallback'
    'gnome-shell: drop down on GNOME through the bundled Shell extension'
    'xdg-desktop-portal: global hotkey on KDE Plasma'
    'libxcursor: X11 sessions'
    'libxi: X11 sessions'
    'libxrandr: X11 sessions'
)
provides=("$_name")
conflicts=("$_name")
options=('!debug' '!strip')
# minisign.pub: upstream release-signing key (key id D52A521E8C1A8DB0), copied from
# packaging/minisign.pub in the dropshade source/release assets.
source=(
    "minisign.pub"
    "SHA256SUMS::$url/releases/download/v$pkgver/SHA256SUMS"
    "SHA256SUMS.minisig::$url/releases/download/v$pkgver/SHA256SUMS.minisig"
)
source_x86_64=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_name-$pkgver-aarch64-linux.tar.gz")
sha256sums=('9401c447a18ecf0e252e0e030cc70993c6c3fc69f9cbb6ce9f9da495d61e3072'
            '6d8bc8f05234f2c63d67a0c883afeaf46a6c8efbef9fe29772c2ee4cbd99fb11'
            '02852af2bbc326a692f1a2be2634ae17d14b8483749e447d2d73f8f5b6c03c26')
sha256sums_x86_64=('12938b1765bd2c2cabffe12be84d38eee10eaffdbef5ebfcf8bd6cc5457b9d69')
sha256sums_aarch64=('0ef5b59c979d5e423b1e6b9ffdc466a445d3b0924dd28685e6ef2816b9a77ee6')

prepare() {
    command -v minisign >/dev/null 2>&1 || {
        echo "dropshade-bin: minisign is required to verify upstream release signatures" >&2
        return 1
    }

    minisign -Vq -p "$srcdir/minisign.pub" -m "$srcdir/SHA256SUMS" -x "$srcdir/SHA256SUMS.minisig" || {
        echo "dropshade-bin: minisign signature verification failed for SHA256SUMS (key id D52A521E8C1A8DB0)" >&2
        return 1
    }

    local comment expected
    comment=$(sed -n 's/^trusted comment: //p' "$srcdir/SHA256SUMS.minisig")
    expected="$_name $pkgver"
    if [ "$comment" != "$expected" ]; then
        echo "dropshade-bin: signed SHA256SUMS is for \"$comment\", expected \"$expected\" (refusing replay)" >&2
        return 1
    fi

    grep -q "  $_name-$pkgver-$CARCH-linux.tar.gz$" "$srcdir/SHA256SUMS" || {
        echo "dropshade-bin: signed SHA256SUMS is missing the expected $CARCH tarball entry" >&2
        return 1
    }

    ( cd "$srcdir" && sha256sum -c --ignore-missing SHA256SUMS ) || {
        echo "dropshade-bin: sha256sum verification against signed SHA256SUMS failed" >&2
        return 1
    }
}

package() {
    cd "$_name-$pkgver-$CARCH-linux"
    local app_id=dev.samuelba.Dropshade
    local extension="$pkgdir/usr/share/gnome-shell/extensions/dropshade@samuelba.dev"

    install -Dm755 dropshade -t "$pkgdir/usr/bin/"
    install -Dm644 "packaging/$app_id.desktop" -t "$pkgdir/usr/share/applications/"
    install -Dm644 "packaging/$app_id.metainfo.xml" -t "$pkgdir/usr/share/metainfo/"
    install -Dm644 packaging/icons/hicolor/scalable/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
    install -Dm644 packaging/icons/hicolor/symbolic/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps/"

    install -Dm644 gnome-extension/*.js gnome-extension/metadata.json gnome-extension/LICENSE -t "$extension/"
    install -Dm644 gnome-extension/icons/*.svg -t "$extension/icons/"
    install -Dm644 gnome-extension/schemas/*.gschema.xml -t "$pkgdir/usr/share/glib-2.0/schemas/"

    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_name/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 gnome-extension/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-gnome-extension"
}
