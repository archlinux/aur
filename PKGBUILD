# Maintainer: Jiri Doubravsky (DoubyCz) <douby@douby.cz>
#
# KeeperFX (Dungeon Keeper remake) - native Linux build from upstream (dkfans),
# built with upstream's CMake build against the system SDL3, so unlike the AppImage
# no library bundling is needed. The freely-redistributable
# KeeperFX data is bundled; the 16 original Dungeon Keeper files (copyright
# EA/Bullfrog) must be supplied by the user from their own copy (GOG/Steam/CD)
# via `keeperfx-install` after installation.

pkgname=keeperfx-git
pkgver=1.4.0.r5648.ga6ea418c0
pkgrel=1
pkgdesc='Dungeon Keeper remake (KeeperFX), native Linux build. Requires you own the original Dungeon Keeper.'
arch=('x86_64')
url='https://github.com/dkfans/keeperfx'
license=('GPL-2.0-or-later')
depends=('sdl3' 'sdl3_image' 'ffmpeg' 'openal' 'luajit' 'libglvnd' 'curl'
         'libspng' 'minizip' 'miniupnpc' 'libnatpmp' 'zlib'
         'zenity')   # graphical first-run folder picker (kdialog auto-used if present instead)
makedepends=('git' 'cmake' 'ninja' 'pkgconf' '7zip')
optdepends=('dungeon-keeper-gog: a source for the original DK files needed by keeperfx-install')
provides=('keeperfx')
conflicts=('keeperfx')
options=('!debug' '!strip')
install="${pkgname}.install"

_branch=master
_datever=1.4.0
_data7z="keeperfx_${_datever//./_}_complete.7z"
# Local checkout name kept separate from $pkgname on purpose: the source URL moved
# from the old DoubyCz fork to upstream dkfans, and makepkg refuses to reuse a cached
# VCS clone whose origin differs. Cloning into a fresh "$_srcname" dir sidesteps the
# "not a clone of ..." abort every existing user would otherwise hit on upgrade.
_srcname=keeperfx
# Same version as POTONGDAT_DOWNLOAD in upstream's prebuilds.mk.
_po2ngdat_tag=v1.0.2.31-d
source=("${_srcname}::git+https://github.com/dkfans/keeperfx.git#branch=${_branch}"
        "po2ngdat::git+https://github.com/dkfans/po2ngdat.git#tag=${_po2ngdat_tag}"
        "${_data7z}::https://github.com/dkfans/keeperfx/releases/download/v${_datever}/${_data7z}")
noextract=("${_data7z}")
sha256sums=('SKIP'
            'SKIP'
            '82d9d5634e8ea6cabb8f62fbd4830b758919893863cd313517af256a3040a279')

pkgver() {
  # Derive a clean VCS version from the bundled data release + commit count + short
  # hash (<datever>.rN.gHASH), independent of upstream's own tag scheme.
  cd "$_srcname"
  printf '%s.r%s.g%s' "$_datever" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  # Upstream's prebuilt libcurl-lin64.a is linked against OpenSSL 3 and calls its ENGINE
  # API, which Arch's OpenSSL 4 no longer has (undefined ENGINE_* at link time). Use the
  # system libcurl via pkg-config instead, as upstream already does on macOS. No-op once
  # upstream stops fetching the prebuilt archive.
  cd "$_srcname"
  sed -i \
    -e '/kfx_fetch(libcurl *"\${KFX_DEPS_BASE}\/[0-9]*\/libcurl-lin64\.tar\.gz")/d' \
    -e 's|^        kfx_imported(curl_static *"\${D}/libcurl/lib/libcurl\.a".*|        pkg_check_modules(CURL REQUIRED IMPORTED_TARGET libcurl)|' \
    -e '/target_link_libraries(curl_static INTERFACE ssl crypto zstd)/d' \
    -e 's|set(KFX_CURL_LIB curl_static)|set(KFX_CURL_LIB PkgConfig::CURL)|' \
    build/cmake/modules/Dependencies.cmake
}

build() {
  # The CMake build downloads its own prebuilt static deps (astronomy/centijson/enet6)
  # and links everything else, SDL3 included, against the system libraries.
  # -ffile-prefix-map strips the build path from debug info / __FILE__ log strings, so the
  # package does not embed a reference to $srcdir (reproducible, avoids the namcap warning),
  # while keeping symbols for crash backtraces (the build is intentionally not stripped).
  # CMake runs `git describe` in the current directory for the in-game version string,
  # so configure from inside the checkout.
  local map="-ffile-prefix-map=$srcdir/$_srcname=."
  cd "$_srcname"
  cmake -S . -B "$srcdir/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_C_FLAGS="$CFLAGS $map" \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS $map"
  cmake --build "$srcdir/build" --target keeperfx

  # The language .dat files in the release 7z are indexed by the engine's string enum, so
  # a master engine on them loses every string added since the release. Build them from
  # this checkout instead; pkg_lang.mk lists the same files upstream packages.
  make -C "$srcdir/po2ngdat"
  local dat po tbl out="$srcdir/langdat"
  grep -oE 'pkg/[a-z0-9_/]+\.dat' pkg_lang.mk | sort -u | while IFS= read -r dat; do
    dat=${dat#pkg/}
    po=lang/${dat#fxdata/}; po=${po%.dat}.po
    [ -f "$po" ] || po+=t
    case $dat in
      *_jpn.dat)           tbl=jp ;;
      *_rus.dat|*_ukr.dat) tbl=ru ;;
      *_chi.dat|*_cht.dat) tbl=ch ;;
      *_kor.dat)           tbl=kr ;;
      *)                   tbl=eu ;;
    esac
    mkdir -p "$out/${dat%/*}"
    "$srcdir/po2ngdat/bin/po2ngdat" -o "$out/$dat" \
      -e "$srcdir/po2ngdat/res/char_encoding_tbl_$tbl.txt" "$po" >/dev/null
  done
}

package() {
  cd "$_srcname"

  # --- engine binary ---
  install -Dm755 "$srcdir/build/keeperfx" "$pkgdir/usr/lib/$pkgname/keeperfx"

  # --- free, redistributable KeeperFX data (official release; free of the 16 owned files) ---
  local fd="$srcdir/freedata"
  rm -rf "$fd"; mkdir -p "$fd"
  7z x -y "-o$fd" "$srcdir/$_data7z" >/dev/null
  install -d "$pkgdir/usr/share/$pkgname"
  local d
  for d in data fxdata ldata levels sound campgns creatrs mods music multiplayer; do
    [ -d "$fd/$d" ] && cp -r "$fd/$d" "$pkgdir/usr/share/$pkgname/"
  done
  [ -f "$fd/keeperfx.cfg" ] && install -Dm644 "$fd/keeperfx.cfg" "$pkgdir/usr/share/$pkgname/keeperfx.cfg"

  # The release 7z only provides the binary assets (graphics, sound).
  # The text data the engine reads (configs, Lua, campaigns, map packs) moves with the code,
  # so take it from this same checkout, laid out like upstream's package.mk does. Otherwise
  # a master engine would run on the configs of the last release.
  local sd="$pkgdir/usr/share/$pkgname"
  cp -r config/creatrs config/fxdata config/mods "$sd/"
  install -Dm644 config/keeperfx.cfg "$sd/keeperfx.cfg"
  cp -r campgns multiplayer "$sd/"
  ( cd levels && find . -type f \( -name '*.cfg' -o -name '*.txt' -o -name '*.toml' \) \
      ! -name readme.txt ! -name personal.cfg ) | while IFS= read -r f; do
    install -Dm644 "levels/$f" "$sd/levels/$f"
  done
  cp -r "$srcdir/langdat/." "$sd/"
  find "$sd" -type d -exec chmod 755 {} +
  find "$sd" -type f -exec chmod 644 {} +

  # --- launcher wrapper ---
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/keeperfx" <<'WRAP'
#!/bin/sh
# KeeperFX launcher: maintain a writable game folder, make sure the original Dungeon
# Keeper data is present (offering a graphical folder picker on a GUI first run), then
# run the engine. Crucially it does NOT launch the engine without data — a GUI user who
# double-clicks the icon would otherwise see nothing happen and no error.
GAMEDIR="${KEEPERFX_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/keeperfx}"
SHARE=/usr/share/keeperfx-git
mkdir -p "$GAMEDIR"
# Deploy the free FX data. Files a package upgrade made newer are refreshed, so the
# configs always match the engine; the user's keeperfx.cfg, saves and the original
# DK files are never overwritten (the package ships none of the latter two).
( cd "$SHARE" && find . -type f ! -path ./keeperfx.cfg ) | while IFS= read -r f; do
  [ "$SHARE/$f" -nt "$GAMEDIR/$f" ] || continue
  mkdir -p "$GAMEDIR/${f%/*}" && cp -p "$SHARE/$f" "$GAMEDIR/$f"
done
[ -e "$GAMEDIR/keeperfx.cfg" ] || cp "$SHARE/keeperfx.cfg" "$GAMEDIR/keeperfx.cfg"
cd "$GAMEDIR" || exit 1

has_data() { [ -f "$GAMEDIR/sound/atlas/bullfrog.sbk" ] || [ -f "$GAMEDIR/data/cube.dat" ]; }
have()     { command -v "$1" >/dev/null 2>&1; }
gui()      { [ -n "$DISPLAY" ] || [ -n "$WAYLAND_DISPLAY" ]; }
# Run a host GUI tool with a clean library path: an AppImage/Flatpak sets LD_LIBRARY_PATH
# to bundled libs, which crashes the system zenity/kdialog. Harmless for the native build.
sysrun()   { env -u LD_LIBRARY_PATH "$@"; }

# Portable "pick an existing directory": GTK zenity (GNOME/Fedora/Ubuntu) or Qt kdialog (KDE).
pick_dir() {
  if   have zenity;  then sysrun zenity  --file-selection --directory \
         --title="Select your original Dungeon Keeper folder (GOG install dir / CD 'keeper')"
  elif have kdialog; then sysrun kdialog --title "KeeperFX" --getexistingdirectory "$HOME"
  else return 1; fi
}
# Show an error graphically if we can, always echo to the terminal too.
notify_err() {
  echo "$1" >&2
  gui || return 0
  if   have zenity;  then sysrun zenity  --error --title="KeeperFX" --text="$1" 2>/dev/null
  elif have kdialog; then sysrun kdialog --title "KeeperFX" --error "$1"          2>/dev/null
  fi
}

if ! has_data; then
  echo "KeeperFX needs the original Dungeon Keeper files (you must own the game)." >&2
  echo "From a terminal import them with:  keeperfx-install /path/to/DungeonKeeper" >&2

  # Graphical first run: offer a folder picker and import the data for the user.
  if gui && { have zenity || have kdialog; }; then
    src=$(pick_dir)
    [ -n "$src" ] && [ -d "$src" ] && keeperfx-install "$src"
  fi

  if ! has_data; then
    notify_err "No Dungeon Keeper data found.

Run  keeperfx-install /path/to/DungeonKeeper  (your GOG install dir, or the 'keeper' folder from CD) and start KeeperFX again."
    exit 1
  fi
fi

exec /usr/lib/keeperfx-git/keeperfx "$@"
WRAP
  chmod 755 "$pkgdir/usr/bin/keeperfx"

  # --- helper to import the original DK files (lowercased, no-clobber) ---
  cat > "$pkgdir/usr/bin/keeperfx-install" <<'INST'
#!/bin/sh
# Copy the original Dungeon Keeper files into the KeeperFX game folder.
# Usage: keeperfx-install /path/to/original/DungeonKeeper   (GOG install dir, or CD 'keeper' folder)
# Forgiving about the exact folder: accepts the DK root, its inner `data` folder, OR a
# parent directory that contains the install — it locates the data and imports the right root.
SRC="$1"
GAMEDIR="${KEEPERFX_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/keeperfx}"
[ -n "$SRC" ] && [ -d "$SRC" ] || { echo "Usage: keeperfx-install /path/to/original/DungeonKeeper"; exit 1; }

# Resolve the real DK root: find the signature file cube.dat (any depth/case) and take its
# grandparent — cube.dat lives in <root>/data/cube.dat, so this yields <root> whether the
# user picked the root, the inner `data` folder, or a parent containing the game.
cube=$(find "$SRC" -maxdepth 4 -iname 'cube.dat' 2>/dev/null | head -1)
if [ -n "$cube" ]; then
  SRC=$(CDPATH= cd -- "$(dirname "$(dirname "$cube")")" && pwd)
  echo "Using Dungeon Keeper data in: $SRC"
else
  echo "No Dungeon Keeper data (cube.dat) found under: $1" >&2
  echo "Select your GOG install folder or the CD 'keeper' folder." >&2
  exit 1
fi

mkdir -p "$GAMEDIR"
cp -rn /usr/share/keeperfx-git/. "$GAMEDIR/" 2>/dev/null || true
for sub in data ldata sound levels; do
  [ -d "$SRC/$sub" ] || continue
  ( cd "$SRC/$sub" && find . -type f ) | while IFS= read -r f; do
    lc=$(printf '%s' "$f" | tr 'A-Z' 'a-z'); lc="${lc#./}"
    dest="$GAMEDIR/$sub/$lc"
    [ -e "$dest" ] || { mkdir -p "$(dirname "$dest")"; cp "$SRC/$sub/$f" "$dest"; }
  done
done

if [ -f "$GAMEDIR/data/cube.dat" ]; then
  echo "Original DK data copied into $GAMEDIR. Start the game with:  keeperfx"
else
  echo "Import finished but data/cube.dat is missing in $GAMEDIR — the selected folder looks incomplete." >&2
  exit 1
fi
INST
  chmod 755 "$pkgdir/usr/bin/keeperfx-install"

  # --- desktop entry + icons ---
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/keeperfx.desktop" <<'DESK'
[Desktop Entry]
Type=Application
Name=KeeperFX
Comment=Open source remake and fan expansion of Dungeon Keeper
Exec=keeperfx
Icon=keeperfx
Categories=Game;StrategyGame;
Terminal=false
DESK
  local sz src
  for sz in 16 32 48 64 128 256 512; do
    src=$(ls "res/keeperfx_icon$(printf %03d "$sz")-"*bpp.png 2>/dev/null | tail -1) || true
    [ -n "$src" ] && install -Dm644 "$src" "$pkgdir/usr/share/icons/hicolor/${sz}x${sz}/apps/keeperfx.png"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE" 2>/dev/null || true
}
