# Maintainer: 00ein00 Ein420@proton.me

pkgname=nakagawa-recomp-git
_repo=Nakagawa-Recomp
pkgver=0.0.4.r353.g337a5ab
pkgrel=1
pkgdesc='Static recompiler that turns a PSP game disc image you own into a native program (experimental)'
arch=('x86_64')
url='https://github.com/Jstar269/Nakagawa-Recomp'
license=('GPL-3.0-or-later')
depends=(
  # BUILD PACKAGE translates a game to C and compiles it on the user's machine:
  'gcc'
  'make'
  'python>=3.14' # runs tools/nk_cli.py; upstream accepts 3.14 and 3.15
  'pkgconf'      # the game Makefile probes sdl3-ttf through pkg-config
  # The player, and what every game build links against or includes:
  'sdl3'              # libSDL3.so and its headers
  'sdl3_ttf'          # launcher text (loaded at run time, so namcap can't see it)
  'vulkan-icd-loader' # libvulkan
  'vulkan-headers'    # <vulkan/vulkan.h>
  'vulkan-driver'     # any ICD: vulkan-radeon, vulkan-intel, nvidia-utils, ...
  # The menu icons go under /usr/share/icons/hicolor:
  'hicolor-icon-theme'
)
makedepends=('cmake' 'git' 'ninja')
optdepends=('xdg-utils: open the saves and build folders from the launcher')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
# makepkg's default -flto=auto is not something upstream's CI ever builds with.
options=('!lto')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_repo"
  local _desc
  if _desc=$(git describe --long --tags --abbrev=7 --match 'v[0-9]*' 2>/dev/null); then
    # v0.0.4-123-gabcdef0 -> 0.0.4.r123.gabcdef0
    sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' <<<"$_desc"
  else
    printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd "$_repo"
  # Upstream builds with -Werror. A GCC newer than upstream's CI adds warnings
  # (the Release build is -O3), and a warning must not fail a package build.
  sed -i 's/add_compile_options(-Wall -Wextra -Werror)/add_compile_options(-Wall -Wextra)/' CMakeLists.txt
}

build() {
  # Same configuration upstream's CI builds for its Linux Release player.
  cmake -S "$_repo" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=gcc \
    -DBUILD_PLAYER=ON \
    -Wno-dev
  cmake --build build --target nakagawa_player

  # Menu icons, drawn by the project's own generator from its logo
  # (the same artwork the player embeds); standard library only.
  cd "$_repo"
  local _s
  for _s in 16 32 48 64 128 256 512; do
    python tools/make_app_icon.py --png "$_s" "$srcdir/icon-$_s.png"
  done
}

check() {
  # Linking and SDL loading only; a real run needs a display and a game.
  SDL_VIDEODRIVER=offscreen ./build/nakagawa_player --help | grep -q 'Usage: nakagawa_player'
}

package() {
  local _lib=/usr/lib/nakagawa-recomp
  cd "$_repo"

  # Upstream's own install layout (tools/stage_install.py): the player finds
  # tools/nk_cli.py at ../source/tools from its own folder.
  #
  # bin/: the player and the UI assets it loads from beside itself.
  install -Dm755 "$srcdir/build/nakagawa_player" "$pkgdir$_lib/bin/nakagawa_player"
  cp -r --no-preserve=ownership "$srcdir/build/assets" "$pkgdir$_lib/bin/"
  find "$pkgdir$_lib/bin/assets" -type d -exec chmod 755 {} +
  find "$pkgdir$_lib/bin/assets" -type f -exec chmod 644 {} +

  # source/: what BUILD PACKAGE reads (Python tools, Makefile, runtime C
  # sources, assets) every time a game is built. It stays read-only: builds
  # and caches go to the per-user data folder (~/.local/share/Nakagawa).
  # The whole committed tree, as upstream's own installer stages it. Nothing is
  # left out on purpose: the build's HLE manifest check opens the test files
  # that handlers cite as evidence (tests/native/*.c, tools/test_*.py), so
  # trimming tests/ made every game build fail with
  # "cites non-existent evidence file".
  install -d "$pkgdir$_lib/source"
  git archive HEAD | tar -x -C "$pkgdir$_lib/source"

  # Precompile the tools; a read-only install can't cache bytecode on first run.
  # Only a speed-up, so a file that doesn't compile is not worth failing for.
  python -m compileall -q -d "$_lib/source/tools" "$pkgdir$_lib/source/tools" || true

  # Launcher. The player finds tools/nk_cli.py and the runtime sources by their
  # place next to its own executable (bin/ beside source/), so the wrapper
  # starts it by its real path. The install is read-only, but the game Makefile
  # writes its SDL3/Vulkan discovery cache to $BUILD_ROOT (default: build/ in
  # the cwd, i.e. inside the install), so point that at a per-user cache.
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/nakagawa-recomp" <<EOF
#!/bin/sh
: "\${BUILD_ROOT:=\${XDG_CACHE_HOME:-\$HOME/.cache}/nakagawa-recomp/make}"
export BUILD_ROOT
exec $_lib/bin/nakagawa_player "\$@"
EOF

  # Menu entry. StartupWMClass is the app id the player gives SDL (NK_APP_DESKTOP_ID).
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/nakagawa-recomp.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Version=1.5
Name=Nakagawa Recomp
GenericName=PSP Game Recompiler
Comment=Turn a PSP game you own into a native program and play it
Exec=nakagawa-recomp
TryExec=nakagawa-recomp
Icon=nakagawa-recomp
Terminal=false
Categories=Game;Emulator;
Keywords=PSP;PlayStation Portable;recompiler;recompilation;
StartupWMClass=nakagawa-recomp
EOF

  local _s
  for _s in 16 32 48 64 128 256 512; do
    install -Dm644 "$srcdir/icon-$_s.png" \
      "$pkgdir/usr/share/icons/hicolor/${_s}x${_s}/apps/nakagawa-recomp.png"
  done

  # GPL-3.0-or-later is covered by the licenses package; the vendored code's notices are not.
  install -Dm644 NOTICE.md CREDITS.md -t "$pkgdir/usr/share/licenses/$pkgname"
  cp -r --no-preserve=ownership third_party/licenses "$pkgdir/usr/share/licenses/$pkgname/third_party"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
