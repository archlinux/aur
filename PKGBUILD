# Maintainer: Zeus-Deus
#
# Installing this never changes your defaults. Each of these is a separate,
# per-user choice with an `off` that puts back what was there:
#   gust --default on        folders and "Show in folder"
#   gust --bind-keys on      Super+Shift+F (Omarchy)
#   gust --file-dialogs on   Open and Save dialogs in other apps

pkgname=gust-fm
# The commit tagged v0.1.1.
_commit=f48037ae7e91a307fc631b33be1378fcec7e87ac
pkgver=0.1.1
pkgrel=1
pkgdesc="A fast, calm file manager for Omarchy"
arch=('x86_64' 'aarch64')
url="https://github.com/Zeus-Deus/gust"
license=('MIT')
# LTO breaks the cxx-qt bridge: the generated C++ becomes LLVM bitcode and
# the linker drops symbols the Rust side needs, failing with
# "undefined symbol: rust$cxxqtlib1$cxxbridge1$...$qguiapplication_exec".
# Arch enables LTO by default, so this must be explicit.
options=(!lto)
# The AUR's `gust` is a weather app that also installs /usr/bin/gust.
conflicts=('gust')
# Connection and device helpers ship with Gust; connecting remains explicit.
depends=(
  'qt6-base>=6.11.2' 'qt6-declarative>=6.11.2' 'dbus' 'glibc' 'gcc-libs' 'glib2>=2.66'
  'openssh' 'sshfs' 'fuse3' 'rclone'
  'gvfs' 'gvfs-afc' 'gvfs-smb' 'gvfs-nfs' 'gvfs-mtp' 'gvfs-gphoto2' 'gvfs-dnssd'
  'usbmuxd' 'polkit'
  # The interface's typeface.
  'adwaita-fonts'
  # Clipboard, Open with, terminal and folder jump.
  'wl-clipboard' 'xdg-utils' 'xdg-terminal-exec' 'zoxide'
  # Sandboxed thumbnails and Quick Look previews.
  'bubblewrap' 'util-linux' 'imagemagick' 'ffmpegthumbnailer' 'ffmpeg'
  'pipewire-audio' 'poppler'
  # Browse neighbouring images, audio and video in one player.
  'mpv'
  # Archives, USB drives and discs, Open/Save dialogs for other apps.
  'libarchive' 'tar' 'zstd' 'udisks2' 'xdg-desktop-portal'
  'shared-mime-info' 'curl' 'openssl' 'coreutils'
)
makedepends=('rust' 'cargo' 'python' 'pkgconf')
# Tailscale is a network service with its own account: Gust lists its devices
# when you already run it, but never installs it for you.
optdepends=(
  'tailscale: list Tailscale devices to connect to'
  'libraw: RAW preview helper (capability-gated)'
  'perl-image-exiftool: camera metadata (capability-gated)'
  'libreoffice-fresh: sandboxed Office/HTML conversion (capability-gated)'
)
source=("gust-$_commit.tar.gz::https://codeload.github.com/Zeus-Deus/gust/tar.gz/$_commit")
sha256sums=('8c89446ba8bd775d3916f7e3a255a06b2ea42338853ab1d29e745087488e8623')

build() {
  cd "gust-$_commit"
  # No private paths in the program. Without this the build machine's
  # home directory is baked into panic messages from dependencies, so a
  # shipped binary carries strings like /home/<builder>/.cargo/registry/...
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$SRCDEST=/usr/src \
    --remap-path-prefix=$srcdir=/usr/src \
    --remap-path-prefix=$HOME/.cargo/registry=/usr/src/cargo-registry"
  export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-$(nproc)}"
  # Owns the build lease and records source/executable digests. Includes
  # cargo build -p gust-ops --bin gust-archive-helper when its source exists.
  python3 packaging/build-artifact.py
}

check() {
  cd "gust-$_commit"
  # Library tests only: the desktop QA suite needs a Wayland session and is
  # run by `just qa` against the release artifact, not by makepkg.
  # Without --required, a test whose optional program is missing (LibreOffice,
  # libraw) is counted as skipped instead of stopping the install.
  # Keep the tests out of the builder's own Gust settings and state.
  local dir="$srcdir/test-home"
  mkdir -p "$dir"/{config,data,state,cache}
  XDG_CONFIG_HOME="$dir/config" XDG_DATA_HOME="$dir/data" \
  XDG_STATE_HOME="$dir/state" XDG_CACHE_HOME="$dir/cache" TMPDIR=/tmp \
  ./tests/run-tests.sh --workspace --package-unit --release
}

package() {
  cd "gust-$_commit"
  install -Dm755 "target/release/gust" "$pkgdir/usr/bin/gust"
  # Archives open through this helper inside a sandbox.
  install -Dm755 "target/release/gust-archive-helper" "$pkgdir/usr/bin/gust-archive-helper"
  install -Dm644 "packaging/gust.desktop" \
    "$pkgdir/usr/share/applications/gust.desktop"
  install -Dm644 "packaging/gust-chooser.desktop" \
    "$pkgdir/usr/share/applications/gust-chooser.desktop"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # No FileManager1 activation file here: that name belongs to whichever
  # file manager the user chose. `gust --default on` writes a per-user one.
  # The file-chooser backend is installed but inert: xdg-desktop-portal uses
  # it only when portals.conf selects it (`gust --file-dialogs on`).
  install -Dm644 "packaging/gust.portal" \
    "$pkgdir/usr/share/xdg-desktop-portal/portals/gust.portal"
  install -Dm644 "packaging/org.freedesktop.impl.portal.desktop.gust.service" \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.gust.service"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
