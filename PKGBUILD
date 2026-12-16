# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=supershot
pkgver=1.3.1
pkgrel=1
pkgdesc='Native GTK4/Libadwaita screenshot tool with annotation, crop and delay timer'
arch=('x86_64' 'aarch64')
url='https://github.com/axpnet/supershot'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'pango'
)
makedepends=(
  'cargo'
  'gettext'
)
optdepends=(
  'xdg-desktop-portal-gnome: screenshot portal on GNOME'
  'xdg-desktop-portal-kde: screenshot portal on KDE Plasma'
  'xdg-desktop-portal-wlr: screenshot portal on wlroots compositors'
  'xdg-desktop-portal-gtk: generic screenshot portal'
  'grim: fallback capture on Wayland (with slurp)'
  'slurp: area selection for the grim fallback'
  'spectacle: fallback capture tool'
  'gnome-screenshot: fallback capture tool on X11'
  'scrot: fallback capture tool on X11'
  'maim: fallback capture tool on X11'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fac3940f4ae52acbef9b025272be952463797b28989a913efea240f20abed4d7')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # libintl is part of glibc; gettext-sys would otherwise build a bundled
  # gettext whose LTO objects fail to link under makepkg's default flags.
  export GETTEXT_SYSTEM=1
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # libintl is part of glibc; gettext-sys would otherwise build a bundled
  # gettext whose LTO objects fail to link under makepkg's default flags.
  export GETTEXT_SYSTEM=1
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  # Upstream installer shared by every packaging channel: binary, desktop
  # entry, schema, metainfo, icons, man page, translations, docs.
  ./scripts/install.sh "$pkgdir" /usr
}
