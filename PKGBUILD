# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=tables
pkgver=0.1.3
pkgrel=1
pkgdesc="A native, minimal spreadsheet app, inspired by Apple Notes."
url="https://github.com/taylorotwell/tables"
arch=('x86_64' 'aarch64')
license=('custom')
depends=('glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('git' 'cargo' 'imagemagick')
options=('!debug')
source=("git+https://github.com/taylorotwell/tables.git#tag=v${pkgver}"
        "${pkgname}.desktop"
        "set-app-id.patch")
b2sums=('22bb7778d0a744aa3a41d05d03893246d87741433e81ee5072c306bda02b96f4856e1b6e44eb2e6b15412e7ba28c313daa9907e6b9107a45294e9ad2c5b6ce6c'
        'a3bf36e40983afb787afbddedc5ded8ebad4b20170de42022fb2648f2d243eb16b58338877cf6198d5d49c37d68ef735a55b9de5940ef0c06880d9408627460a'
        'fbd924d3b463ad20cbc2acd1459705cfcfaaefda3723e19084151d914587484da9c2526c884e31d9c927b82864a34012c64740ee6087884b2dd37b15d99d3990')

prepare() {
  cd "${srcdir}/${pkgname}"
  # Set the Wayland app_id / X11 WM_CLASS to match tables.desktop
  patch -Np1 -i "${srcdir}/set-app-id.patch"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features

  local size
  for size in 16 32 48 64 128 256 512; do
    magick assets/icon.png -resize "${size}x${size}" "icon-${size}.png"
  done
}

check() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -Dm0644 -t "${pkgdir}/usr/share/applications/" "${srcdir}/${pkgname}.desktop"

  local size
  for size in 16 32 48 64 128 256 512; do
    install -Dm0644 "icon-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/${pkgname}.png"
  done
}
