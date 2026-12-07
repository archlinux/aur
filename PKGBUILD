# Maintainer: ember-ana <aur.public at following domain> (https://thei.rs)
_pkgname="sable"
pkgname="${_pkgname}-git"
pkgver=26.12.3.r9.gd6a8da7
pkgrel=1
pkgdesc="An almost stable Matrix client."
arch=("x86_64")
url="https://git.sable.moe/SableClient/sable-next"
license=("AGPL-3.0-only")
# https://git.sable.moe/SableClient/sable-next/src/commit/d6a8da77b86688349013096a548314d7f2e351e7/electron/package.json#L29
_electron="electron45"
depends=(
  # https://gitlab.archlinux.org/archlinux/packaging/packages/cinny-desktop/-/blob/7c248e0fff3f5883564236f56382630215a76855/PKGBUILD
  "openssl"
  # namcap
  "nspr" "libpipewire" "libpulse"
  # https://www.electron.build/docs/linux#pacman-package-pacman
  "gtk3" "libnotify" "nss" "libxss" "libxtst" "xdg-utils" "at-spi2-core" "libsecret"
  # use system electron
  "$_electron"
)
makedepends=(
  # vcs
  "git"
  # native packages + frontend
  "nodejs>=24.0.0" "pnpm" "rust" "rust-wasm"
  # calls wasm-opt during build
  "binaryen"
)
source=(
  "${_pkgname}::git+${url}.git"
  "${_pkgname}.desktop"
  "${_pkgname}.sh"
)
b2sums=(
  "SKIP"
  "62eb6cad8ba4c101daa953dd5726ccc605def65cb725c26ae8288955261b59badbeae344c325e11072b13ee966b8fe56f5de96244593465bbab0d2b17281317c"
  "0eb2b542eb31cc6d944173344032aef75d2b68272f6b45d2a8008a4fcbfa12548d31ca3c794ccc761768034971681acb89b8f431ec0f90491170d9667029e97e"
)
options=('!lto' '!strip')

provides=("sable")
conflicts=("sable")

pkgver() {
  cd "$srcdir/$_pkgname"
  git describe --long --abbrev=7 --tags --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/$_pkgname"
  pnpm install --frozen-lockfile

  # get wasm-bindgen, i haven't found a better way to do this - be my guest!
  cargo install wasm-bindgen-cli --version $(grep -zoP 'name = "wasm-bindgen"\nversion = "\K[^"]+' Cargo.lock) --root "$srcdir/$_pkgname"
  mv "$srcdir/$_pkgname/bin"/* "$srcdir/$_pkgname/node_modules/.bin/"

  # https://git.sable.moe/SableClient/sable-next/src/commit/d6a8da77b86688349013096a548314d7f2e351e7/electron/build.mjs#L15
  local native_pkg
  for native_pkg in "sable-node" "sable-audiofox"
  do
    pushd "crates/${native_pkg}"
    cargo fetch --locked --target host-tuple
    popd
  done
}

build() {
  cd "$srcdir/$_pkgname"
  # override CFLAGS because arch default ones don't play nicely with wasm
  CFLAGS="-O2 -pipe -fexceptions -Wp,-D_FORTIFY_SOURCE=3 -Wformat -Werror=format-security -fno-omit-frame-pointer -mno-omit-leaf-frame-pointer" pnpm run build
  pnpm --dir electron package \
    --linux \
    --dir \
    -c.electronDist="/usr/lib/$_electron" \
    -c.electronVersion="$(</usr/lib/${_electron}/version)"
}

package() {
  cd "$srcdir/$_pkgname"
  install -d "$pkgdir/usr/lib/$_pkgname"
  cp -a electron/release/linux-unpacked/* "$pkgdir/usr/lib/$_pkgname/"
  find "$pkgdir/usr/lib/$_pkgname" -type d -exec chmod 755 {} +
  chmod 4755 "$pkgdir/usr/lib/$_pkgname/chrome-sandbox"

  install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "static/icons/logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  for size in 32x32 64x64 128x128; do
  install -Dm644 "src-tauri/icons/$size.png" "$pkgdir/usr/share/icons/hicolor/${size}/apps/$_pkgname.png"
  done
  install -Dm644 "src-tauri/icons/128x128@2x.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"

  cd "$srcdir"
  install -Dm644 "sable.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm755 "sable.sh" "$pkgdir/usr/bin/$_pkgname"
}
