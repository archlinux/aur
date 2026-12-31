# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=pclink
_app_id=xyz.bytedz.PCLink
pkgver=5.2.2
pkgrel=1
_fc_ver=0.2.1
pkgdesc="Desktop app for secure remote PC control and management"
arch=('x86_64' 'aarch64')
url="https://bytedz.com/products/pclink"
license=(
  'AGPL-3.0-or-later'
  'LicenseRef-BYTEDz-Commercial-License'
)
depends=(
  'gst-libav'
  'gst-plugin-pipewire'
  'gst-plugins-bad'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugins-ugly'
  'gstreamer'
  'gtk3'
  'libayatana-appindicator'
  'libnice'
  'libnotify'
  'playerctl'
  'python-av'
  'python-click'
  'python-cryptography'
  'python-distro'
  'python-fastapi'
  'python-gobject'
  'python-jinja'
  'python-mss'
  'python-multipart'
  'python-pillow'
  'python-prettytable'
  'python-psutil'
  'python-qrcode'
  'python-questionary'
  'python-requests'
  'python-websockets'
  'python-yaml'
  'sudo'
  'systemd'
  'uvicorn'
  'which'
  'xdg-desktop-portal'
  'xdg-utils'
)
makedepends=(
  'cargo'
  'clang'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
  'setconf'
)
checkdepends=('desktop-file-utils')
optdepends=(
  'grim: Screenshot support for wlroots-based compositors'
  'power-profiles-daemon: Required for Energy Pulse Extension'
  'python-pynput: Fallback for input control, required for Media Master Extension'
  'python-evdev: Input control on Wayland'
  'python-pyperclip: Fallback for clipboard support'
  'python-pystray: Fallback for system tray'
  'spectacle: Screenshot support on KDE Plasma'
  'speedtest-cli: Required for Network Speed Engine Extension'
  'wl-clipboard: Clipboard support on Wayland'
)
source=("PCLink-$pkgver.tar.gz::https://github.com/BYTEDz/PCLink/archive/refs/tags/v$pkgver.tar.gz"
        "FerrumCast-${_fc_ver}.tar.gz::https://github.com/BYTEDz/FerrumCast/archive/refs/tags/v${_fc_ver}.tar.gz")
sha256sums=('ede9c6e53a80d627d525ff7b110b1494808cb10f25beaa16f0234a8e7ad92a0c'
            '6bafe109b9eb860b300219dc32386ce1c8ac724bebf1e57cba76188da63f20f2')

prepare() {
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --manifest-path "FerrumCast-${_fc_ver}/Cargo.toml" --locked --target host-tuple

  cd "PCLink-$pkgver"

  # Replace placeholders in service file
  setconf "scripts/linux/$pkgname.service.template" ExecStart "/usr/bin/$pkgname"
  setconf "scripts/linux/$pkgname.service.template" WorkingDirectory "%h"
  setconf "scripts/linux/$pkgname.service.template" ProtectHome "false"

  # Remove User/Group from service file as they are invalid
  sed -i '/User/,/Group/d' "scripts/linux/$pkgname.service.template"
}

build() {
  pushd "FerrumCast-${_fc_ver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  popd

  cd "PCLink-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "PCLink-$pkgver"
  desktop-file-validate "${_app_id}.desktop"
}

package() {
  cd "PCLink-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
  install -Dm755 "$srcdir/FerrumCast-${_fc_ver}/target/release/ferrumcast" -t \
    "${pkgdir}${site_packages}/$pkgname/assets/bin/"

  install -Dm755 "scripts/linux/$pkgname-power-wrapper" -t "$pkgdir/usr/bin/"
  install -Dm755 scripts/linux/test-power-permissions -t "$pkgdir/usr/bin/"
  install -dm750 "$pkgdir/etc/sudoers.d/"
  install -m440 "scripts/linux/$pkgname-sudoers" "$pkgdir/etc/sudoers.d/$pkgname"
  install -Dm644 "scripts/linux/$pkgname.service.template" \
    "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  install -Dm644 scripts/linux/99-uinput.rules -t "$pkgdir/usr/lib/udev/rules.d/"
  install -Dm644 "assets/${pkgname}_icon.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/${_app_id}.svg"
  install -Dm644 "${_app_id}.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "scripts/linux/$pkgname.1" -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
