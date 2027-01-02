# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgbase=meridian-desktop
pkgname=('meridian-desktop' 'meridian-dm' 'meridian-stream')
_name=meridian
pkgver=0.13.0
pkgrel=1
pkgdesc='Wayland desktop environment and compositor written in Rust with a Vulkan renderer'
arch=('x86_64' 'aarch64')
url='https://meridian.hexmoss.org'
license=('GPL-3.0-or-later')
makedepends=(
  'cargo'
  'clang'
  'cmake'
  'fontconfig'
  'glslang'
  'just'
  'libdisplay-info'
  'libdrm'
  'libinput'
  'libpipewire'
  'libxkbcommon'
  'mesa'
  'pam'
  'polkit'
  'seatd'
  'spirv-tools'
  'systemd-libs'
  'vulkan-icd-loader'
  'wayland'
  'xdg-desktop-portal'
)
checkdepends=('desktop-file-utils')
# ring, opusic-sys, and vorbis_rs compile C code in; makepkg's LTO breaks rustc linking, and debuginfo=2 with thin LTO exhausts RAM.
options=('!lto' '!debug')
source=("$_name-$pkgver.tar.gz::https://github.com/hexmoss-dev/meridian/archive/refs/tags/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('7859662d7fcc04b226564fae659c5cf775fef1cbd389ba6bc5e38af413a10b4f')

_pick() {
  local p="$1" f d; shift
  for f; do
    d="$srcdir/$p/$f"
    mkdir -p "$(dirname "$d")"
    mv "$f" "$d"
    rmdir -p --ignore-fail-on-non-empty "$(dirname "$f")"
  done
}

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  BINDIR=/usr/bin \
    LIBEXECDIR=/usr/lib/meridian \
    POLKIT_AGENT_HELPER=/usr/lib/polkit-1/polkit-agent-helper-1 \
    cargo build --frozen --release \
      -p meridian \
      -p meridian-connect \
      -p meridian-cursor-theme \
      -p meridian-daemon \
      -p meridian-dm \
      -p meridian-dmem \
      -p meridian-greeter \
      -p meridian-keyboard \
      -p meridian-keyring \
      -p meridian-keyring-pam \
      -p meridian-lock \
      -p meridian-picture-loader \
      -p meridian-polkit-agent \
      -p meridian-portal \
      -p meridian-recorder \
      -p meridian-settings \
      -p meridian-shell \
      -p meridian-sound-theme \
      -p meridian-stream
  target/release/meridian-cursor-theme data/cursors target/release/icons
  target/release/meridian-sound-theme data/sounds/sounds.toml target/release/sounds
}

check() {
  cd "$_name-$pkgver"
  sed \
    -e 's|@bindir@|/usr/bin|g' \
    -e 's|@libexecdir@|/usr/lib/meridian|g' \
    -e 's|@datadir@|/usr/share|g' \
    data/org.hexmoss.meridian.Settings.desktop.in > "$srcdir/org.hexmoss.meridian.Settings.desktop"
  desktop-file-validate "$srcdir/org.hexmoss.meridian.Settings.desktop"
  rm -f "$srcdir/org.hexmoss.meridian.Settings.desktop"

  local entry name out check_copy
  for entry in \
    data/meridian.desktop.in \
    data/desktop-menu/meridian-background.desktop.in \
    data/desktop-menu/meridian-displays.desktop.in \
    data/item-menu/meridian-wallpaper.desktop.in; do
    name="$(basename "${entry%.in}")"
    out="$srcdir/$name"
    check_copy="$srcdir/validate-$name"
    sed \
      -e 's|@bindir@|/usr/bin|g' \
      -e 's|@libexecdir@|/usr/lib/meridian|g' \
      -e 's|@datadir@|/usr/share|g' \
      "$entry" > "$out"
    ! grep -q '@[a-z]*dir@' "$out"
    sed -e '/^DesktopNames=/d' -e '/^OnlyShowIn=meridian;$/d' "$out" > "$check_copy"
    desktop-file-validate "$check_copy"
    rm -f "$out" "$check_copy"
  done
}

package_meridian-desktop() {
  license=('GPL-3.0-or-later' 'MIT' 'Apache-2.0' 'OFL-1.1' 'Unicode-3.0' 'CC-BY-SA-4.0')
  depends=(
    'dbus'
    'fontconfig'
    'glibc'
    'hicolor-icon-theme'
    'libcap'
    'libdisplay-info'
    'libdrm'
    'libgcc'
    'libinput'
    'libpipewire'
    'libxcrypt'
    'libxkbcommon'
    'mesa'
    'pam'
    'polkit'
    'seatd'
    'systemd-libs'
    'vulkan-icd-loader'
    'wayland'
    'xdg-desktop-portal'
  )
  optdepends=(
    'meridian-dm: Wayland display manager and greeter'
    'meridian-stream: remote display streaming client and host'
    'meridian-spiral: file manager and desktop icons'
    'meridian-agora: software manager'
    'meridian-blink: Markdown editor with live preview'
    'meridian-caret: GPU-rendered Wayland terminal'
    'meridian-chord: text editor'
    'meridian-frame: image viewer'
    'meridian-locus: system monitor'
    'meridian-pulse: audio player'
    'meridian-reel: video player'
    'meridian-tally: desktop calculator'
    'xorg-xwayland: run X11 applications'
    'xdg-desktop-portal-gtk: fallback portal dialogs'
    'networkmanager: Wi-Fi, wired network, and VPN controls'
    'bluez: Bluetooth device management'
    'wireplumber: PipeWire audio session manager'
    'udisks2: removable drive mounting and disk management'
    'upower: battery status and power notifications'
    'power-profiles-daemon: power profile switching'
    'xdg-user-dirs: standard user home directories'
    'noto-fonts-emoji: color emoji rendering'
    'ffmpeg: hardware-accelerated VA-API video decoding'
    'dav1d: software AV1 image and video decoding'
    'libvpx: software VP9 video decoding'
    'openh264: software H.264 video decoding'
  )
  provides=('meridian' 'meridian-keyring' 'meridian-picture-loader')
  conflicts=('meridian')
  backup=(
    'etc/fonts/conf.d/60-meridian-fonts.conf'
    'etc/pam.d/meridian-lock'
  )
  install=meridian-desktop.install

  cd "$_name-$pkgver"
  rm -rf "$srcdir/dm" "$srcdir/stream"
  DESTDIR="$pkgdir" JUST_TEMPDIR="$srcdir" PAM_MODULE_DIR=/usr/lib/security \
    just prefix=/usr libexec=/usr/lib/meridian install

  install -Dm644 "$pkgdir/etc/modules-load.d/meridian-i2c.conf" \
    "$pkgdir/usr/lib/modules-load.d/meridian-i2c.conf"
  rm -f "$pkgdir/etc/modules-load.d/meridian-i2c.conf"
  rmdir --ignore-fail-on-non-empty "$pkgdir/etc/modules-load.d"

  # Expose the sandboxed loader on PATH so third-party toolkit apps find it without LIBEXECDIR.
  ln -s ../lib/meridian/meridian-picture-loader "$pkgdir/usr/bin/meridian-picture-loader"

  install -Dm644 crates/meridian-picture-loader/LICENSE-MIT \
    "$pkgdir/usr/share/licenses/meridian-desktop/LICENSE-MIT"
  install -Dm644 data/fonts/Manrope-OFL.txt \
    "$pkgdir/usr/share/licenses/meridian-desktop/Manrope-OFL.txt"
  install -Dm644 data/fonts/Roboto-OFL.txt \
    "$pkgdir/usr/share/licenses/meridian-desktop/Roboto-OFL.txt"
  install -Dm644 data/locale-data-LICENSE.txt \
    "$pkgdir/usr/share/licenses/meridian-desktop/locale-data-LICENSE.txt"
  install -Dm644 data/words/LICENSE.txt \
    "$pkgdir/usr/share/licenses/meridian-desktop/words-LICENSE.txt"

  (
    cd "$pkgdir"
    _pick dm \
      usr/bin/mdm \
      usr/bin/meridian-greeter \
      etc/pam.d/meridian-greeter \
      etc/pam.d/meridian-login \
      etc/pam.d/meridian-pin \
      usr/lib/sysusers.d/meridian-dm.conf \
      usr/lib/tmpfiles.d/meridian-dm.conf \
      usr/lib/systemd/system/meridian-dm.service

    _pick stream \
      usr/bin/meridian-stream \
      usr/lib/meridian/meridian-stream-serve \
      usr/lib/meridian/meridian-uinput-helper \
      etc/pam.d/meridian-stream \
      usr/lib/systemd/system/meridian-uinput.socket \
      usr/lib/systemd/system/meridian-uinput.service \
      usr/lib/systemd/user/meridian-stream.service
  )
}

package_meridian-dm() {
  pkgdesc='Display manager and Wayland greeter for Meridian'
  depends=(
    "meridian-desktop=$pkgver-$pkgrel"
    'fontconfig'
    'glibc'
    'libgcc'
    'libxkbcommon'
    'pam'
  )
  backup=(
    'etc/pam.d/meridian-greeter'
    'etc/pam.d/meridian-login'
    'etc/pam.d/meridian-pin'
  )

  mv "$srcdir/dm"/* "$pkgdir/"
}

package_meridian-stream() {
  pkgdesc='Remote display streaming client and host service for Meridian'
  depends=(
    'glibc'
    'libcap'
    'libgcc'
    'libpipewire'
    'pam'
    'vulkan-icd-loader'
    'wayland'
  )
  optdepends=(
    'meridian-desktop: integrate host streaming with the Meridian session and keyring'
    'ffmpeg: hardware-accelerated VA-API video decoding'
    'dav1d: software AV1 video decoding'
    'libvpx: software VP9 video decoding'
    'openh264: software H.264 video decoding'
  )
  backup=('etc/pam.d/meridian-stream')
  install=meridian-stream.install

  mv "$srcdir/stream"/* "$pkgdir/"
}
