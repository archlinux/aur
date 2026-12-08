# Maintainer: loki5512344 <lolpop334gg at gmail dot com>
# Contributor: finesoldat1k <https://github.com/finesoldat1k>
pkgname=anishka-git
pkgver=continuous.r0.gde5ca30
pkgrel=1
pkgdesc='Anime search and streaming app using public sources (development version)'
arch=('x86_64')
url='https://github.com/finesoldat1k/anishka'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'gtk3' 'glib2' 'at-spi2-core'
         'cairo' 'pango' 'fontconfig' 'gdk-pixbuf2' 'wayland' 'libepoxy'
         'libglvnd' 'mpv' 'pipewire-jack' 'gsettings-desktop-schemas' 'hicolor-icon-theme' 'xdg-utils')
makedepends=('clang' 'cmake' 'curl' 'git' 'glib2-devel' 'ninja' 'pkgconf' 'python' 'unzip' 'util-linux' 'xz')
provides=('anishka')
conflicts=('anishka' 'anishka-bin')
options=('!strip' '!debug')
source=('anishka::git+https://github.com/finesoldat1k/anishka.git#branch=main')
sha256sums=('SKIP')

pkgver() {
  cd anishka
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

# Prefer an existing SDK. Bootstrap this version once only when needed.
_flutter_version=3.50.2

_supports_flutter() {
  local info version dart_version
  info=$("$1" --suppress-analytics --no-version-check --version) || return 1
  version=$(sed -nE 's/^Flutter ([^[:space:]]+).*/\1/p' <<< "$info")
  dart_version=$(sed -nE 's/.*Dart ([^[:space:]]+).*/\1/p' <<< "$info")
  [[ -n "$version" && -n "$dart_version" ]] || return 1
  [[ "$version" == "$_flutter_version" ]] || return 1
  (( $(vercmp "$dart_version" 3.14.2) >= 0 &&
     $(vercmp "$dart_version" 4.0.0) < 0 ))
}

_cache_flutter() (
  local cache_dir=$1 sdk_dir=$2 staging lock_fd
  mkdir -p "$cache_dir" || return 1
  # Publish a complete checkout atomically; concurrent makepkg runs share it.
  exec {lock_fd}> "$cache_dir/flutter.lock" || return 1
  flock "$lock_fd" || return 1
  [[ -x "$sdk_dir/bin/flutter" ]] && return 0
  if [[ -e "$sdk_dir" ]]; then
    printf 'Incomplete Flutter cache: %s. Select another SDK with ANISHKA_FLUTTER.\n' "$sdk_dir"
    return 1
  fi
  printf 'Caching Flutter %s in %s\n' "$_flutter_version" "$sdk_dir"
  staging=$(mktemp -d "$cache_dir/flutter-$_flutter_version.XXXXXX") || return 1
  if ! git clone --depth=1 --single-branch --branch "$_flutter_version" \
      https://github.com/flutter/flutter.git "$staging/sdk"; then
    rmdir "$staging" 2>/dev/null || true
    return 1
  fi
  mv "$staging/sdk" "$sdk_dir" || return 1
  rmdir "$staging"
)

_setup_flutter() {
  export FLUTTER_SUPPRESS_ANALYTICS=true
  export DART_SUPPRESS_ANALYTICS=true
  export CI=true

  local candidate cache_dir sdk_dir
  if [[ -n ${ANISHKA_FLUTTER:-} ]]; then
    candidate=$(command -v -- "$ANISHKA_FLUTTER") || {
      printf 'Flutter executable not found: %s\n' "$ANISHKA_FLUTTER"
      return 1
    }
    _flutter_bin=$(realpath -e "$candidate") || return 1
    if ! _supports_flutter "$_flutter_bin"; then
      printf 'ANISHKA_FLUTTER requires exactly Flutter %s with Dart >= 3.14.2 and < 4.0.0.\n' "$_flutter_version"
      return 1
    fi
  elif candidate=$(command -v flutter) && _supports_flutter "$candidate"; then
    _flutter_bin=$(realpath -e "$candidate") || return 1
  else
    cache_dir=$(realpath -m "${ANISHKA_BUILD_CACHE:-${XDG_CACHE_HOME:-$HOME/.cache}/anishka-build}") || return 1
    sdk_dir="$cache_dir/flutter-$_flutter_version"
    _cache_flutter "$cache_dir" "$sdk_dir" || return 1
    _flutter_bin="$sdk_dir/bin/flutter"
    if ! _supports_flutter "$_flutter_bin"; then
      printf 'Cached Flutter is unusable: %s. Select an SDK with ANISHKA_FLUTTER.\n' "$_flutter_bin"
      return 1
    fi
  fi
  printf 'Using Flutter: %s\n' "$_flutter_bin"
}

_run_flutter() {
  "$_flutter_bin" --suppress-analytics --no-version-check "$@"
}

_prepare_dart_registrant() {
  # Give Flutter's generated registrant a package URI instead of a build path.
  python - <<'PY'
import json
from pathlib import Path

path = Path('.dart_tool/package_config.json')
config = json.loads(path.read_text())
packages = config['packages']
app = next(package for package in packages if package['name'] == 'anishka')
registrant = {
    'name': '_anishka_build',
    'rootUri': 'flutter_build/',
    'packageUri': './',
    'languageVersion': app['languageVersion'],
}
updated = [package for package in packages if package['name'] != registrant['name']]
updated.append(registrant)
if packages != updated:
    config['packages'] = updated
    path.write_text(json.dumps(config, indent=2) + '\n')
PY
}

prepare() {
  _setup_flutter
  cd "$srcdir/anishka"
  _run_flutter precache --linux
  # Reuse the normal pub cache (or the caller's PUB_CACHE), even after -C.
  # Respect the committed lockfile and avoid registry requests on warm builds.
  if ! _run_flutter pub get --offline --enforce-lockfile; then
    printf 'Resolving dependencies online to populate the pub cache...\n'
    _run_flutter pub get --enforce-lockfile
  fi
}

build() {
  # Also resolve the SDK for makepkg --noextract, which skips prepare().
  _setup_flutter
  cd "$srcdir/anishka"
  _prepare_dart_registrant
  _run_flutter build linux --release --no-pub
}

package() {
  cd "$srcdir/anishka"
  local bundle=build/linux/x64/release/bundle
  install -dm755 "$pkgdir/usr/lib/anishka" "$pkgdir/usr/bin"
  # Let fakeroot assign package ownership; retain modes, links and timestamps.
  cp -a --no-preserve=ownership "$bundle/anishka" "$bundle/data" "$bundle/lib" \
    "$pkgdir/usr/lib/anishka/"
  ln -s ../lib/anishka/anishka "$pkgdir/usr/bin/anishka"
  install -Dm644 linux/com.finesoldatik.anishka.desktop \
    "$pkgdir/usr/share/applications/com.finesoldatik.anishka.desktop"
  install -Dm644 linux/runner/resources/app_icon.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.finesoldatik.anishka.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
