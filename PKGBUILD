# Maintainer: taxin-404 <taxin404@duck.com>
# Maintainer: LimesKey <arch@limeskey.com>
# Contributor: luohoa97 <luohoa97@users.noreply.github.com>
#
# Builds a tagged release. cordial-git builds the tip of main; its header lists
# what differs on purpose, and everything else not about which commit gets built
# should stay identical between the two.
#
# .github/workflows/release.yml runs makepkg on this file for every tag and
# attaches the result to the GitHub release, which cordial-bin then repackages.

pkgname=cordial
pkgver=0.37.10
pkgrel=1
pkgdesc="Run Roblox's official Android build natively (downloaded on first run)"
arch=('x86_64')
url="https://github.com/luohoa97/cordial"
license=('GPL-3.0-or-later AND MIT AND Apache-2.0 AND 0BSD AND BSD-3-Clause')
depends=(
  # Linked: what readelf -d lists for the two main binaries.
  'cairo'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'libadwaita'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'pango'
  'webkitgtk-6.0'
  # Found with dlopen or dlsym at run time, so namcap cannot see them.
  'fontconfig'
  'libglvnd'
  'libxkbcommon'
  'vulkan-icd-loader'
  'wayland'
  'zlib'
  # Owns the icon directories.
  'hicolor-icon-theme'
)
makedepends=(
  'boost'
  'cargo'
  # AOSP bionic does not compile with GCC; native/CMakeLists.txt refuses it.
  'clang'
  'cmake'
  'gettext'
  'git'
  # Headers for the audio backends. Without them the build still succeeds, with
  # that backend compiled out and no sound from it.
  'alsa-lib'
  'libpipewire'
  'libpulse'
)
# deno runs the plugin tests, which skip themselves without it. The rest are for
# the VR mode's arm64 test image and Vulkan layout probes.
checkdepends=(
  'deno'
  'lld'
  'llvm'
  'vulkan-headers'
)
optdepends=(
  'alsa-lib: sound without a sound server'
  'android-tools: copy the Quest build off a headset for Play in VR'
  'bubblewrap: kernel sandbox for plugins'
  'deno: run plugins, which are all off until you allow one'
  'gamemode: performance CPU governor while playing'
  'libpipewire: sound through PipeWire'
  'libpulse: sound through PulseAudio'
  'libx11: X11 session support'
  'libxinerama: choose a monitor under X11'
  'mangohud: performance overlay'
  'openxr: Play in VR'
  'org.freedesktop.secrets: keep sign-ins in a keyring instead of a file'
  'vkbasalt: sharpening and anti-aliasing'
)
install="$pkgname.install"
options=('!lto')
source=(
  "git+$url.git#tag=v$pkgver"
  # Submodules as sources, so prepare() stays off the network. SKIP is safe for
  # them: the commit being built pins each one by hash.
  "git+https://github.com/minecraft-linux/mcpelauncher-linker.git"
  "git+https://github.com/minecraft-linux/android_bionic.git"
  "git+https://github.com/minecraft-linux/android_core.git"
  "git+https://github.com/ChristopherHX/libjnivm.git"
  # The externals dynarmic compiles; it has others that stay unfetched.
  "git+https://github.com/azahar-emu/dynarmic.git"
  "dynarmic-fmt::git+https://github.com/fmtlib/fmt.git"
  "dynarmic-mcl::git+https://github.com/azahar-emu/mcl.git"
  "dynarmic-robin-map::git+https://github.com/Tessil/robin-map.git"
  "dynarmic-xbyak::git+https://github.com/herumi/xbyak.git"
  "dynarmic-zydis::git+https://github.com/zyantific/zydis.git"
  "dynarmic-zycore::git+https://github.com/zyantific/zycore-c.git"
)
# The first covers the commit the tag names, so a moved tag fails here. It can
# only be written after tagging, because this file is in that commit.
sha256sums=('49e5c6d46eef559694c590df1b85d4002d682d5f7e10039a1727d066c4dd2d03'
            'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP'
            'SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP')

# The web view needs the feature in both crates. `vr` is Play in VR.
_features=cordial-shell/webview,cordial-runtime/webview,cordial-runtime/vr

prepare() {
  cd cordial

  # Point every submodule at the clone makepkg already made. Git refuses local
  # paths for submodules unless protocol.file.allow says otherwise.
  git submodule init
  git config submodule.third_party/mcpelauncher-linker.url "$srcdir/mcpelauncher-linker"
  git config submodule.third_party/libjnivm.url "$srcdir/libjnivm"
  git config submodule.third_party/dynarmic.url "$srcdir/dynarmic"
  git -c protocol.file.allow=always submodule update

  cd "$srcdir/cordial/third_party/mcpelauncher-linker"
  git submodule init
  git config submodule.bionic.url "$srcdir/android_bionic"
  git config submodule.core.url "$srcdir/android_core"
  git -c protocol.file.allow=always submodule update

  cd "$srcdir/cordial/third_party/dynarmic"
  git submodule init externals/{fmt,mcl,robin-map,xbyak,zydis,zycore}
  local name
  for name in fmt mcl robin-map xbyak zydis zycore; do
    git config "submodule.$name.url" "$srcdir/dynarmic-$name"
  done
  git -c protocol.file.allow=always submodule update

  cd "$srcdir/cordial"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd cordial
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CC=clang CXX=clang++
  cargo build --frozen --release --features "$_features"
  # package() ships these copies: check() builds into the same target/release
  # and can relink the binaries there.
  install -Dm755 -t "$srcdir/bin" target/release/cordial-{shell,run,rosemary,session}
}

check() {
  cd cordial
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CC=clang CXX=clang++
  # The config makes the tests reuse the dependencies and the C++ build()
  # compiled. Plain --release and the debug profile both cost far more.
  #
  # The skipped tests depend on the builder's session, not on the package. The
  # two secrets tests write to the login keyring of whoever runs makepkg, and
  # the deep_link one needs gvfs and a session bus.
  cargo --config packaging/check.toml test --frozen --release --workspace --features "$_features" -- \
    --skip secrets::tests::a_session_survives_the_round_trip_through_the_service \
    --skip secrets::tests::a_plaintext_store_is_adopted_and_destroyed \
    --skip deep_link::tests::gio_reshapes_a_roblox_link
}

package() {
  cd cordial

  # Without the webview features the build still succeeds, and account settings
  # silently do nothing.
  readelf -d "$srcdir/bin/cordial-run" | grep -q webkit || {
    echo "cordial-run is not linked to WebKitGTK" >&2
    return 1
  }

  # The shell looks for the other three beside itself.
  install -Dm755 -t "$pkgdir/usr/bin" "$srcdir"/bin/cordial-{shell,run,rosemary,session}
  ln -s cordial-shell "$pkgdir/usr/bin/cordial"

  local manifest plugin
  for manifest in plugins/*/plugin.json; do
    plugin=${manifest%/*}
    install -Dm644 -t "$pkgdir/usr/share/cordial/$plugin" "$plugin"/*
  done

  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" \
    packaging/icons/hicolor/scalable/apps/*.svg
  install -Dm644 -t "$pkgdir/usr/share/applications" \
    packaging/io.github.luohoa97.Cordial.desktop
  install -Dm644 -t "$pkgdir/usr/share/metainfo" \
    packaging/io.github.luohoa97.Cordial.metainfo.xml
  packaging/install-translations.sh "$pkgdir/usr"

  # Everything linked into the binaries has to ship its notice.
  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 -t "$licenses" LICENSE NOTICE THIRD-PARTY-NOTICES.md
  cd third_party
  install -m644 libbadcpu/LICENSE.upstream "$licenses/libbadcpu-MIT.txt"
  install -m644 libjnivm/LICENSE "$licenses/libjnivm-MIT.txt"
  install -m644 mcpelauncher-linker/LICENSE "$licenses/mcpelauncher-linker-MIT.txt"
  install -m644 mcpelauncher-linker/core/NOTICE "$licenses/aosp-NOTICE.txt"
  install -m644 mocktail-webview/LICENSE "$licenses/mocktail-webview-Apache-2.0.txt"
  install -m644 dynarmic/LICENSE.txt "$licenses/dynarmic-0BSD.txt"
  cd dynarmic/externals
  install -m644 fmt/LICENSE "$licenses/fmt-MIT.txt"
  install -m644 mcl/LICENSE "$licenses/mcl-MIT.txt"
  install -m644 robin-map/LICENSE "$licenses/robin-map-MIT.txt"
  install -m644 xbyak/COPYRIGHT "$licenses/xbyak-BSD-3-Clause.txt"
  install -m644 zydis/LICENSE "$licenses/zydis-MIT.txt"
  install -m644 zycore/LICENSE "$licenses/zycore-MIT.txt"
}
