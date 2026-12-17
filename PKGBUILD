# Maintainer: bigdihh <https://aur.archlinux.org/account/bigdihh>
# Contributor: hexman1999 <https://github.com/hexman1999>

pkgname=antumbra-git
_pkgname=penumbra
pkgver=2.0.0.r57.gce1d4a9
pkgrel=1
pkgdesc='TUI and CLI flash tool for MediaTek devices (Penumbra)'
arch=('x86_64')
url='https://github.com/shomykohai/penumbra'
license=('AGPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libusb' 'systemd-libs')
makedepends=('cargo' 'git')
provides=("antumbra=${pkgver}")
conflicts=('antumbra')
# makepkg's lto option compiles ring's C code to GCC LTO objects, which lld cannot link
options=('!lto')
install=antumbra-git.install
source=("git+$url.git"
        '70-antumbra.rules'
        'antumbra.desktop')
sha256sums=('SKIP'
            '80c21ad612b5a4610a5bdcbeb6dd3aa9c538c85aacebf80c454cc132008baad7'
            '6c5ac1c1be6c5d320d8fb14d62eb677b8c0163ee84792f19f1ef66dd8b835ce1')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"

  # 70-antumbra.rules copies the USB IDs in KNOWN_PORTS; warn when upstream changes them
  local known rules
  known=$(sed -nE 's/^[[:space:]]*\(0x([[:xdigit:]]{4}), 0x([[:xdigit:]]{4}), ConnectionType::.*/\1:\2/p' \
      core/src/port/mod.rs | tr 'A-F' 'a-f' | sort)
  rules=$(sed -nE 's/^ATTRS\{idVendor\}=="([[:xdigit:]]{4})", ATTRS\{idProduct\}=="([^"]+)".*/\1 \2/p' \
      "$srcdir/70-antumbra.rules" | while read -r vid pids; do tr '|' '\n' <<< "$pids" | sed "s/^/$vid:/"; done | sort)
  if [[ $known != "$rules" ]]; then
    warning 'penumbra changed its USB ID list (KNOWN_PORTS); 70-antumbra.rules needs an update.'
  fi
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --package antumbra
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/antumbra -t "$pkgdir/usr/bin/"
  install -Dm644 "$srcdir/70-antumbra.rules" -t "$pkgdir/usr/lib/udev/rules.d/"
  install -Dm644 "$srcdir/antumbra.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 app/res/common/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/antumbra.svg"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
