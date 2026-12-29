# SPDX-License-Identifier: 0BSD
# Maintainer: alvarosdev
pkgname=gentle-shell-gpui-git
_pkgname=gentle-shell-gpui
pkgver=0.1.36.r253.g74f7c3300e
pkgrel=2
pkgdesc='Gentle Shell Desktop for Arch Linux (community package, development branch)'
arch=('x86_64')
url='https://github.com/Gentleman-Programming/gentle-shell-gpui'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'gst-plugins-base-libs' 'gstreamer' 'gtk3' 'hicolor-icon-theme'
         'libgcc' 'libsoup3' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'webkit2gtk-4.1')
makedepends=('fontconfig' 'freetype2' 'git' 'libx11' 'pkgconf' 'rust'
             'vulkan-headers' 'wayland')
optdepends=('git: Git repository integration'
            'gst-plugins-good: WebM video backgrounds'
            'gst-libav: H.264 and HEVC video backgrounds'
            'xorg-xwayland: X11 integration on Wayland')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+$url.git#branch=main" 'LICENSE.gpui')
sha256sums=('SKIP'
            '48c9cc4f0f48812c4efb17e1e335e90fa7f39b8d81fe36ebbfc261f7b9e128bc')

pkgver() {
  cd "$srcdir/$_pkgname"
  git describe --tags --match 'v[0-9]*' --exclude '*-*' --long --abbrev=10 |
    sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd "$srcdir/$_pkgname"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$srcdir/$_pkgname"
  # Omit local build paths in Rust and bundled C sources.
  if [[ $srcdir != *" "* ]]; then
    export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
    export CFLAGS="$CFLAGS -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
  fi
  cargo build --release --frozen --target-dir target -p gentle-shell-gpui -p gentle-shell-server
}

package() {
  cd "$srcdir/$_pkgname"
  install -Dm755 target/release/{gentle-shell-gpui,gentle-shell-server} -t "$pkgdir/usr/bin"
  install -Dm644 packaging/linux/gentle-shell-gpui.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 packaging/icons/icon-512.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/LICENSE.gpui" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [[ -f LICENSE ]]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.upstream"
  fi
}
