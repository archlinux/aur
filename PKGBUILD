# Maintainer: tommahu-arch <tommahu[dash]arch[at]mailbox[dot]org>
# Built without the .NET plugin host: Paint.NET .dll plugins are not available.
# WebAssembly plugins are unaffected.

pkgname=paintrs
pkgver=0.8.0
pkgrel=2
pkgdesc='paint.rs, an image editor in the style of Paint.NET, written in Rust'
arch=('x86_64')
url='https://github.com/daijro/paint.rs'
# Per upstream LICENSE.md, some interface text derived from Paint.NET is not covered by the GPL.
license=('GPL-3.0-or-later' 'MIT' 'LicenseRef-CC-BY-NC-ND-2.5' 'LicenseRef-paintrs-third-party')
# libxkbcommon is loaded with dlopen, so namcap does not detect it
depends=('glibc' 'libgcc' 'libstdc++' 'dav1d' 'libxkbcommon' 'hicolor-icon-theme')
makedepends=('git' 'cargo' 'cmake' 'clang' 'pkgconf' 'python' 'wayland' 'gtk3')
optdepends=(
  'vulkan-icd-loader: Vulkan rendering (this or libglvnd is required)'
  'libglvnd: OpenGL rendering (this or vulkan-icd-loader is required)'
  'wayland: Wayland sessions'
  'libx11: X11 sessions'
  'libxcursor: X11 sessions'
  'libxi: X11 sessions and pen pressure'
  'libxkbcommon-x11: X11 sessions'
  'xdg-desktop-portal: file dialogs'
)
# makepkg's LTO flags break C objects linked into Rust; the dist profile already does fat LTO.
options=('!lto' '!debug')

_commit=9fc7b73936788ab3dfff367d3d5b7dbc107637dd   # tag v0.8.0
_od_commit=92aa6f6c313cac6aa7c716527d2d438ac89250bf
_od_release=v0.1.0-beta.1
# pdn-core has path dependencies at ../../../../../opend2d, so the tree sits two levels deep.

source=("git+${url/%paint.rs/paint.rs.git}#commit=${_commit}"
        "opend2d-${_od_commit}.tar.gz::https://github.com/daijro/opend2d/releases/download/${_od_release}/opend2d-${_od_commit}.tar.gz"
        "crop-after-invert.patch")
noextract=("opend2d-${_od_commit}.tar.gz")
sha256sums=('SKIP'
            'c02bfdc576eb463bb70432ad86beef93e9dcc289c7f73c057b53f224d48974ef'
            'c31dfeae5518bdc8a812e70ee605f6d1a6130b128aa3ef1903ab8653bc2fd8ed')

prepare() {
  # $srcdir/build/wt/paintrs -> up five levels from crates/pdn-core must be $srcdir
  rm -rf "$srcdir/build" "$srcdir/opend2d"
  mkdir -p "$srcdir/build/wt" "$srcdir/opend2d"
  cp -a "$srcdir/paint.rs" "$srcdir/build/wt/paintrs"
  bsdtar -xf "$srcdir/opend2d-${_od_commit}.tar.gz" -C "$srcdir/opend2d" --strip-components=1

  cd "$srcdir/build/wt/paintrs"

  # Local fix: Crop to Selection after Invert Selection kept the full canvas
  # (crop used polygon bounds, which include the document rectangle after invert).
  # Remove once fixed upstream.
  patch -Np1 -i "$srcdir/crop-after-invert.patch"

  export RUSTUP_TOOLCHAIN=stable
  # All targets, not just the host: cargo metadata in package() needs them offline.
  cargo fetch --locked
}

build() {
  cd "$srcdir/build/wt/paintrs"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$srcdir/target"
  # keep build paths out of the binary
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/$pkgname"
  cargo build --frozen --profile dist -p paintrs
}

package() {
  cd "$srcdir/build/wt/paintrs"
  export RUSTUP_TOOLCHAIN=stable
  local lib="$pkgdir/usr/lib/paintrs"

  # paintrs looks for assets/ beside its resolved path.
  install -Dm755 "$srcdir/target/dist/paintrs" "$lib/paintrs"
  install -d "$lib/assets" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership assets/font assets/fonts "$lib/assets/"
  ln -s ../lib/paintrs/paintrs "$pkgdir/usr/bin/paintrs"

  install -Dm644 packaging/linux/paint-rs.desktop "$pkgdir/usr/share/applications/paint-rs.desktop"
  install -Dm644 packaging/linux/paint-rs.xml "$pkgdir/usr/share/mime/packages/paint-rs.xml"
  install -Dm644 assets/app-icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/paint-rs.svg"
  install -Dm644 assets/app-icon.png "$pkgdir/usr/share/icons/hicolor/512x512@2/apps/paint-rs.png"

  local lic="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 -t "$lic" LICENSE LICENSE.md NOTICE.md
  cargo metadata --frozen --format-version 1 > "$srcdir/metadata.json"
  # dav1d is the system library here (dynamically linked), so its notice is only a pointer.
  echo 'dav1d is dynamically linked from the Arch dav1d package.' > "$srcdir/dav1d-notice"
  python scripts/ci/collect_notices.py "$lic/notices" --kind native \
    --metadata "$srcdir/metadata.json" --dav1d-license "$srcdir/dav1d-notice"
}
