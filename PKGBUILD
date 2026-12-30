# Maintainer: Maverick <owsmyf@gmail.com>
# System-level packaging of NextKDE, adapted from upstream's
# Nix packaging (packaging/nix/) and the default kosctl build
# (KOS_BUILD_SPATIAL=OFF). Upstream's kosctl install is a per-user
# deployment into ~/.local; this package installs to /usr instead and
# leaves enabling the desktop to the user (see nextkde.install).

pkgname=nextkde
pkgver=0.2.0
pkgrel=3
pkgdesc="Quickshell desktop shell for KDE Plasma 6 Wayland (top bar, dock, launcher, notifications, settings)"
arch=('x86_64')
url="https://github.com/NextKde/NextKde"
license=('GPL-3.0-or-later' 'GPL-2.0-or-later' 'MIT')
# KWin effect plugins bind to one exact KWin ABI and Quickshell is
# supported on 0.3.x only, so both are pinned. Rebuild (pkgrel bump)
# on every KWin point release.
depends=(
  'quickshell>=0.3' 'quickshell<0.4'
  'kwin>=6.6' 'kwin<6.9'
  'plasma-desktop'
  'qt6-base' 'qt6-declarative' 'qt6-quick3d' 'qt6-svg'
  'qt6-imageformats' 'qt6-5compat' 'qt6-wayland' 'qt6-tools'
  'kwindowsystem' 'kiconthemes' 'kglobalaccel' 'kio' 'kconfig'
  'ki18n' 'kguiaddons' 'kcmutils' 'kcoreaddons' 'kdecoration'
  'kservice' 'flatpak' 'ostree' 'gnupg' 'libarchive'
  'gtk3' 'gtk4' 'fcitx5' 'python' 'curl' 'fontconfig' 'libepoxy'
)
makedepends=(
  'cmake' 'ninja' 'go' 'extra-cmake-modules'
  'wayland' 'wayland-protocols' 'pkgconf' 'gettext'
  'vulkan-headers' 'libxcb' 'qt6-translations'
)
optdepends=(
  'wl-clipboard: clipboard history'
  'cliphist: clipboard history'
  'brightnessctl: brightness control'
  'spectacle: screenshots'
  'networkmanager: network integration'
  'pipewire: audio integration'
  'bluez: Bluetooth integration'
)
install=nextkde.install
source=(
  "NextKDE-$pkgver-source.tar.gz::https://github.com/NextKde/NextKde/releases/download/v$pkgver/NextKDE-v$pkgver-source.tar.gz"
  'kos-shell-init'
  'gtk-env-guard.patch'
)
sha256sums=(
  'd51a63d23ef1210905de87be7d2c40097b8537c8f9d80573d6ccdc95b97c3cbf'
  '15861ac0a53b3871a72634b850e1f5ff3bb891431964fe71862e7d67e653f265'
  '698d0e1c61a9505a9025dc11f98fe0a4e31d2e395ede77afb33a66e32e715566'
)

prepare() {
  cd "NextKDE-v$pkgver"
  # Guard the generated GTK env script against a deleted .so after
  # uninstall (otherwise LD_PRELOAD errors on every process start).
  patch -Np1 -i "$srcdir/gtk-env-guard.patch"
  # Fetch Go modules here so build() runs offline.
  export GOMODCACHE="$srcdir/gomodcache"
  (cd services/data-service && go mod download)
}

build() {
  cd "NextKDE-v$pkgver"
  export GOMODCACHE="$srcdir/gomodcache"
  export GOPROXY=off
  # Core: kos-platform, kos-settings, kos-data-service, surface-shape
  # QML module and the KWin plugins/decoration. Spatial (OpenCV/ONNX
  # depth engine) stays OFF, matching upstream's kosctl default; it is
  # managed from Settings instead.
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_TESTING=OFF \
    -DKOS_BUILD_KWIN_PLUGINS=ON \
    -DKOS_BUILD_SPATIAL=OFF
  cmake --build build
  # The glass effect is a separate CMake project upstream.
  cmake -S kwin/glass -B build-glass -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib
  cmake --build build-glass
}

package() {
  cd "NextKDE-v$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  DESTDIR="$pkgdir" cmake --install build-glass
  # CMake installs the autostart entry under <prefix>/etc; on Arch it
  # belongs in /etc/xdg/autostart.
  if [[ -d "$pkgdir/usr/etc" ]]; then
    install -dm755 "$pkgdir/etc"
    cp -r "$pkgdir/usr/etc/." "$pkgdir/etc/"
    rm -rf "$pkgdir/usr/etc"
  fi

  # Shell QML tree (upstream has no install() rules for it on purpose;
  # kosctl and the Nix package copy it from the source tree).
  install -dm755 "$pkgdir/usr/share/kos-desktop"
  cp -r shell shared "$pkgdir/usr/share/kos-desktop/"
  rm -rf "$pkgdir/usr/share/kos-desktop/shell/native" \
         "$pkgdir/usr/share/kos-desktop/shared/demo-ui"
  find "$pkgdir/usr/share/kos-desktop" \
    \( -name CMakeLists.txt -o -name 'test_*.mjs' -o -name 'test_*.py' \) -delete
  install -dm755 "$pkgdir/usr/share/shared"
  cp -r shared/qml "$pkgdir/usr/share/shared/"
  cp -r shared/Icons "$pkgdir/usr/share/shared/"
  rm -f "$pkgdir/usr/share/shared/Icons/CMakeLists.txt" \
        "$pkgdir/usr/share/shared/qml/CMakeLists.txt"
  find "$pkgdir/usr/share/shared/qml" -maxdepth 1 -name 'test_*.mjs' -delete

  # Default widget packages.
  install -dm755 "$pkgdir/usr/share/kos/default-widgets"
  cp -r widgets/. "$pkgdir/usr/share/kos/default-widgets/"

  # Desktop takeover package (core install: without the opt-in
  # lockscreen contents, mirroring kosctl install).
  install -dm755 "$pkgdir/usr/share/plasma/shells"
  cp -r apps/lockscreen "$pkgdir/usr/share/plasma/shells/org.kos.desktop"
  rm -rf "$pkgdir/usr/share/plasma/shells/org.kos.desktop/contents/lockscreen" \
         "$pkgdir/usr/share/plasma/shells/org.kos.desktop/tests" \
         "$pkgdir/usr/share/plasma/shells/org.kos.desktop/README.md" \
         "$pkgdir/usr/share/plasma/shells/org.kos.desktop/README.zh-CN.md"

  # systemd user units, adapted from the per-user templates to /usr.
  install -dm755 "$pkgdir/usr/lib/systemd/user"
  # kos-data.service is installed by CMake to share/systemd/user.
  if [[ -f "$pkgdir/usr/share/systemd/user/kos-data.service" ]]; then
    mv "$pkgdir/usr/share/systemd/user/kos-data.service" \
       "$pkgdir/usr/lib/systemd/user/"
    rmdir --ignore-fail-on-non-empty "$pkgdir/usr/share/systemd/user" \
                                     "$pkgdir/usr/share/systemd"
  fi
  sed -e 's|%h/.local/libexec/kos-platform|/usr/libexec/kos-platform|g' \
      -e 's|%h/.local/share/kos/platform/kwin/window-bridge.js|/usr/share/kos/platform/kwin/window-bridge.js|g' \
    packaging/systemd/kos-platform.service \
    > "$pkgdir/usr/lib/systemd/user/kos-platform.service"
  sed -e 's|@QS_EXEC@|/usr/bin/quickshell|g' \
      -e 's|QML2_IMPORT_PATH=%h/.config/quickshell/kos:%h/.local/lib/qt6/qml|QML2_IMPORT_PATH=%h/.config/quickshell/kos:/usr/lib/qt6/qml|' \
    packaging/systemd/kos-shell.service.in \
    > "$pkgdir/usr/lib/systemd/user/kos-shell.service"
  # The shell config is synced from the packaged tree at login.
  sed -i 's|^Requires=kos-platform.service|Requires=kos-platform.service kos-shell-init.service|' \
    "$pkgdir/usr/lib/systemd/user/kos-shell.service"
  cat > "$pkgdir/usr/lib/systemd/user/kos-shell-init.service" <<'EOF'
[Unit]
Description=KOS shell config initializer
PartOf=graphical-session.target

[Service]
Type=oneshot
ExecStart=/usr/libexec/kos-shell-init

[Install]
WantedBy=graphical-session.target plasma-workspace-wayland.target
EOF
  install -Dm755 "$srcdir/kos-shell-init" "$pkgdir/usr/libexec/kos-shell-init"

  # Desktop entries.
  install -dm755 "$pkgdir/usr/share/applications"
  sed 's|^Exec=kos-settings|Exec=/usr/bin/kos-settings|' \
    packaging/desktop/kos-settings.desktop.in \
    > "$pkgdir/usr/share/applications/kos-settings.desktop"
  sed 's|@KOS_PLATFORM_EXEC@|/usr/libexec/kos-platform|g' \
    packaging/desktop/org.kos.Platform.desktop.in \
    > "$pkgdir/usr/share/applications/org.kos.Platform.desktop"
  sed 's|@KOS_SHELL_EXEC@|/usr/bin/quickshell|g' \
    packaging/desktop/org.kos.Shell.desktop.in \
    > "$pkgdir/usr/share/applications/org.kos.Shell.desktop"

  # Release record (kosctl version reads it in packaged deployments).
  install -dm755 "$pkgdir/usr/share/kos"
  printf '{"version":"%s","revision":"v%s","dirty":false,"tag":"v%s"}\n' \
    "$pkgver" "$pkgver" "$pkgver" > "$pkgdir/usr/share/kos/release.json"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
