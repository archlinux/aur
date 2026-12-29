# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation/Mesmerize>
# Mesmerize's panel applets: window previews on hover in the app list, quiet exit at logout, tray icons
# with their path, explicit Bluetooth connect, calendar reminders in the tray calendar (hover text).
# Standalone copy of packaging/mesmerize-cosmic-applets/PKGBUILD for the AUR: the patches, rebrand.py,
# assle.svg and text-outline.py come from the Mesmerize repository at the pinned commit below.
#
# cosmic-applets is by System76 (GPL-3.0-only). The install step is upstream's justfile.
pkgname=mesmerize-cosmic-applets
pkgver=1.12.0.mz7
pkgrel=2
epoch=1
pkgdesc='Panel applets (Mesmerize; from COSMIC applets by System76: window previews, reminders in the tray calendar)'
arch=(x86_64)
url=https://github.com/TheAssFoundation/Mesmerize
license=(GPL-3.0-only)
groups=(cosmic)
depends=(cosmic-icon-theme dbus libgcc glibc libinput libpipewire libpulse libxkbcommon systemd-libs util-linux)
makedepends=(cargo clang git just python)
provides=("cosmic-applets=1:1.12.0")
conflicts=(cosmic-applets)
options=(!lto)
_tag=epoch-1.12.0
_commit=c0fca14c85d3f0f2c32065dbc5b3c6382afe89d8
_mzcommit=2bdbd83de332e9b9331843ca12e4c2dc9d1d911d
source=("git+https://github.com/pop-os/cosmic-applets.git#tag=${_tag}"
        "mesmerize::git+https://github.com/TheAssFoundation/Mesmerize.git#commit=${_mzcommit}")
b2sums=('SKIP'
        'SKIP')

prepare() {
  # the build keeps its cargo cache in the build folder unless the builder set one (AUR builds set nothing)
  export CARGO_HOME="${CARGO_HOME:-$srcdir/cargo-home}"
  local mz="$srcdir/mesmerize/packaging/mesmerize-cosmic-applets"
  local mzi="$srcdir/mesmerize/packaging/mesmerize-iced"
  cd cosmic-applets
  [[ $(git rev-parse HEAD) == "$_commit" ]] || { echo "tag $_tag is not $_commit" >&2; return 1; }
  git apply --check "$mz"/0001-app-list-window-previews-on-hover.patch
  git apply "$mz"/0001-app-list-window-previews-on-hover.patch
  git apply --check "$mz"/0002-Applets-leave-quietly-when-the-panel-or-the-display-.patch
  git apply "$mz"/0002-Applets-leave-quietly-when-the-panel-or-the-display-.patch
  git apply --check "$mz"/0003-status-area-announce-tray-icons-with-their-path-as-K.patch
  git apply "$mz"/0003-status-area-announce-tray-icons-with-their-path-as-K.patch
  git apply --check "$mz"/0004-bluetooth-explicit-connect.patch
  git apply "$mz"/0004-bluetooth-explicit-connect.patch
  git apply --check "$mz"/0005-applet-time-reminder-tooltip.patch
  git apply "$mz"/0005-applet-time-reminder-tooltip.patch
  # Mesmerize's name where people read it (see ../mesmerize-branding)
  python3 -I "$mz/rebrand.py" .
  python3 -I "$mz/rebrand.py" --check .
  # the App Library button is the desktop's start button: it carries the Assle logo
  cp "$mz/assle.svg" cosmic-panel-app-button/data/icons/scalable/apps/com.system76.CosmicPanelAppButton.svg
  cargo fetch --locked
  # outlined system fonts (mesmerize-iced/text-outline.py patches the renderers cargo just fetched)
  python3 -I "$mzi/text-outline.py" "${CARGO_HOME:?}/git/checkouts"
  # the text of a notification takes the font chosen in Settings, not always the generic one
  sed -i 's/let mut font = Font::default();/let mut font: Font = cosmic::font::default();/' "$CARGO_HOME"/git/checkouts/cosmic-notifications-*/*/cosmic-notifications-util/src/markup.rs
  grep -q 'cosmic::font::default' "$CARGO_HOME"/git/checkouts/cosmic-notifications-*/*/cosmic-notifications-util/src/markup.rs
}

build() {
  cd cosmic-applets
  just build-release --frozen
}

package() {
  cd cosmic-applets
  just rootdir="$pkgdir" install
}
