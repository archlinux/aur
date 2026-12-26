# Maintainer: ChHsiching <https://aur.archlinux.org/account/ChHsich>
# Source-build package. CI (update-packaging.yml) rewrites pkgver/sha256sums.

pkgname=bongo-cat-todo
pkgver=1.5.0
pkgrel=2
pkgdesc="Tauri 2 desktop pet cat with a todo list and mail notifier (fork of BongoCat, source build)"
arch=(x86_64 aarch64)
url="https://github.com/ChHsiching/bongocat-todo"
license=(MIT)
depends=(
  cairo
  gdk-pixbuf2
  glib2
  glibc
  gst-plugins-good
  gtk3
  hicolor-icon-theme
  libappindicator
  libgcc
  libsoup3
  libx11
  libxtst
  systemd-libs
  webkit2gtk-4.1
)
makedepends=(
  cargo
  git
  nodejs
  npm
  pnpm
)
conflicts=(bongo-cat-todo-bin bongo-cat-todo-git)
# The release profile already strips debug symbols.
options=(!debug)

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# sha256sums rewritten by CI at release time.
sha256sums=('a2c82ba46a0c9a26f53db0426c8022f9e012c0e7ae64bd7468b09c42b153d481')

prepare() {
  cd "$srcdir/bongocat-todo-$pkgver" || return
  # Pre-fetch Rust deps using the workspace Cargo.lock (root Cargo.toml has
  # [workspace] members = ["src-tauri"]). Per Arch Rust package guidelines.
  # --target restricts to the build arch; --locked honors Cargo.lock exactly.
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$srcdir/bongocat-todo-$pkgver" || return
  # makepkg.conf injects -flto=auto into CFLAGS/CXXFLAGS. The `ring` crate
  # (pulled in by rustls in the mail plugin) compiles C/asm via the `cc` crate
  # which reads CFLAGS. LTO bitcode objects from ring's C core produce
  # "undefined symbol: ring_core_*" at link time with ld.lld. Strip -flto
  # from the compiler flags to fix this. See:
  # https://github.com/rust-lang/rust/issues/142752
  export CFLAGS="${CFLAGS//-flto=auto/}"
  export CXXFLAGS="${CXXFLAGS//-flto=auto/}"
  # Full Tauri build: pnpm install -> beforeBuildCommand (pnpm build / vite,
  # produces dist/) -> cargo build --release (tauri-build reads dist/ via
  # frontendDist). --no-bundle skips .deb/.rpm/.appimage; we only want the
  # raw binary.
  SKIP_INSTALL_SIMPLE_GIT_HOOKS=1 pnpm install --frozen-lockfile
  pnpm tauri build --no-bundle
}

package() {
  cd "$srcdir/bongocat-todo-$pkgver" || return

  # Tauri applies the Linux mainBinaryName even with --no-bundle.
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"

  # Tauri looks up resources by productName, not the Linux binary name.
  local assets="$pkgdir/usr/lib/BongoCat Todo/assets"
  install -Dm644 src-tauri/assets/tray.png "$assets/tray.png"
  cp -R src-tauri/assets/models "$assets/"
  find "$assets/models" -type f -exec chmod 644 {} +

  # .desktop
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/bongo-cat-todo.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=BongoCat Todo
Exec=bongo-cat-todo
Icon=bongo-cat-todo
Categories=Utility;
Comment=Tauri 2 desktop pet cat with a todo list and mail notifier
StartupWMClass=bongo-cat-todo
Terminal=false
EOF

  # Icons
  install -Dm644 "src-tauri/icons/128x128.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/bongo-cat-todo.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/bongo-cat-todo.png"
  install -Dm644 "src-tauri/icons/icon.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/bongo-cat-todo.png"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
