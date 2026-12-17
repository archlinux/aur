# Maintainer: sim1222 <kokt@sim1222.com>

# Coming from the development install (scripts/install-session.sh): run its current version
# first and type only the sudo lines it prints, which move its old
# /usr/share/wayland-sessions/kokewm.desktop out of this package's way; type its rm line
# only if pacman -Qo says no package owns that file. Never use pacman --overwrite.
# Afterwards pick "kokeWM (dev)" once in GDM to stay on that build.

pkgname=kokewm-git
pkgver=r18.92d3d49b39b8
pkgrel=1
pkgdesc='Floating Wayland compositor with a Vulkan renderer and a C# policy host'
arch=('x86_64')
url='https://github.com/sim1222/kokeWM'
license=('GPL-3.0-or-later' 'MIT')
depends=(
  'bash'
  'coreutils'
  'dbus'
  'dotnet-runtime-11.0'
  'gawk'
  'glibc'
  'grep'
  'libgcc'
  'libinput'
  'libpipewire'
  'libxkbcommon'
  'mesa'
  'seatd'
  'systemd'
  'systemd-libs'
  'vulkan-driver'
  'vulkan-icd-loader'
)
makedepends=('cargo' 'clang' 'dotnet-sdk-11.0' 'git' 'jq' 'pkgconf')
optdepends=(
  'xwayland-satellite: X11 applications'
  'fcitx5: default input method'
  'xdg-desktop-portal: desktop portal frontend'
  'xdg-desktop-portal-kde: default portal backend'
  'xdg-desktop-portal-gnome: screen casting and screenshots'
  'xdg-desktop-portal-gtk: Inhibit portal'
  'pipewire: screen cast streams'
  'alacritty: default terminal shortcut'
  'wofi: default launcher shortcuts'
  'dolphin: default file manager shortcut'
  'swaylock: default lock shortcut'
  'alsa-utils: default volume shortcuts (amixer)'
  'light: default brightness shortcuts'
  'libnotify: policy error notifications (notify-send)'
  'shaderc: user shaders in GLSL (glslc)'
  'spirv-tools: user shaders (spirv-opt, spirv-val)'
  'dotnet-targeting-pack-11.0: compile policies against the reference assemblies'
  'noto-fonts: default decoration fonts'
  'noto-fonts-cjk: CJK fallback fonts'
)
provides=('kokewm')
conflicts=('kokewm')
# The session profile keeps line tables, debug assertions and overflow checks: no strip and
# no makepkg debug flags over it. !lto keeps -flto away from the C that build scripts compile.
options=('!strip' '!debug' '!lto')
source=('kokewm::git+https://github.com/sim1222/kokeWM.git#branch=main')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/kokewm" || return 1
  local count hash
  count=$(git rev-list --count HEAD) || return 1
  hash=$(git rev-parse --short=12 HEAD) || return 1
  printf 'r%s.%s\n' "$count" "$hash"
}

# Runs one stage of scripts/system-install.sh with HOME and the Cargo and NuGet caches under
# $srcdir, so that the build does not fill the builder's own (rustup's toolchains and any
# .cargo/config.toml above $srcdir are still the builder's).
_system_install() (
  cd "$srcdir/kokewm" || return 1
  # An inherited KOKEWM_CAPPED would skip the stage's own memory cap and timeout.
  unset KOKEWM_CAPPED
  export RUSTUP_TOOLCHAIN=stable
  # rustup keeps finding its toolchains after HOME moves.
  if [[ -z ${RUSTUP_HOME:-} && -n ${HOME:-} ]]; then
    export RUSTUP_HOME="$HOME/.rustup"
  fi
  export HOME="$srcdir/build-home"
  export XDG_CACHE_HOME="$HOME/cache" XDG_CONFIG_HOME="$HOME/config" XDG_DATA_HOME="$HOME/data"
  export CARGO_HOME="$srcdir/cargo-home"
  export NUGET_PACKAGES="$srcdir/nuget-packages" DOTNET_CLI_HOME="$srcdir/dotnet-home"
  export NUGET_HTTP_CACHE_PATH="$srcdir/nuget-http" NUGET_SCRATCH="$srcdir/nuget-scratch"
  mkdir -p "$HOME" "$CARGO_HOME" "$NUGET_HTTP_CACHE_PATH" "$NUGET_SCRATCH" || return 1
  scripts/system-install.sh "$1"
)

prepare() {
  _system_install fetch
}

build() {
  KOKEWM_BUILD_ID="$pkgver-$pkgrel" CARGO_NET_OFFLINE=true NuGetAudit=false _system_install build
}

package() {
  cd "$srcdir/kokewm" || return 1
  scripts/system-install.sh install "$pkgdir" "$pkgname"
}

# No check(): the test gate needs a 32G memory cap and a second full build, the GPU tests a GPU.
