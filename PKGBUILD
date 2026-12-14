# Maintainer: hotline1337 <denuvo at tuta dot io>

_pkgname="discord-phoenix"
pkgname="${_pkgname}-sunbird-prerelease-bin"
pkgver=2.0.101497
pkgrel=1
_sunbird_ver="2026.12.13.2208-6e2a14fcb-pre.1797199733"
_sunbird_rev="6e2a14fcb6288cf0721e0b9f6937738ecf33322a"
pkgdesc="Discord Phoenix (development channel) with the Sunbird pre-release runtime"
arch=("x86_64")
url="https://github.com/sunbird-tools/sunbird"
license=(
  "LicenseRef-custom"
  "EUPL-1.2"
)
depends=(
  "alsa-lib"
  "at-spi2-core"
  "cairo"
  "dbus"
  "expat"
  "gcc-libs"
  "glib2"
  "glibc"
  "gtk3"
  "hicolor-icon-theme"
  "libcups"
  "libpulse"
  "libva"
  "libx11"
  "libxcb"
  "libxcomposite"
  "libxcursor"
  "libxdamage"
  "libxext"
  "libxfixes"
  "libxkbcommon"
  "libxkbcommon-x11"
  "libxrandr"
  "mesa"
  "nspr"
  "nss"
  "pango"
  "pciutils"
  "systemd-libs"
  "xdg-utils"
)
makedepends=(
  "brotli"
  "desktop-file-utils"
  "imagemagick"
)
optdepends=(
  "gnome-keyring: Secret Service login storage when no other keyring is running"
  "gst-plugins-base-libs: GStreamer media capture support"
  "libpipewire: Wayland screen sharing and PipeWire audio capture"
  "xdg-desktop-portal: Wayland screen sharing, screenshots, and global shortcuts"
)
provides=(
  "${_pkgname}=${pkgver}"
  "${_pkgname}-sunbird=${pkgver}"
)
conflicts=(
  "${_pkgname}"
  "${_pkgname}-bin"
  "${_pkgname}-sunbird"
  "${_pkgname}-sunbird-bin"
)
options=("!strip" "!debug")

# Upstream manifest: https://discord.com/api/updates/distributions/phoenix/manifests/latest?channel=development&platform=linux&arch=x64
_distro_url="https://development.dl2.discordapp.net/distro/phoenix/development/linux/x64/${pkgver}/full.distro"
_sunbird_release="https://github.com/sunbird-tools/sunbird/releases/download/prerelease-build"
_sunbird_raw="https://raw.githubusercontent.com/sunbird-tools/sunbird"
_icon_sizes=(16 22 24 32 48 64 128 256)

source=(
  "${_pkgname}-${pkgver}.distro::${_distro_url}"
  "sunbird-prerelease-${_sunbird_ver}.tar.gz::${_sunbird_release}/site.tar.gz"
  "sunbird-LICENSE-${_sunbird_rev}::${_sunbird_raw}/${_sunbird_rev}/LICENSE"
  "discord-phoenix.desktop"
  "sunbird-launcher.sh"
  "com.discord.libdiscord-512.png"
)
noextract=(
  "${_pkgname}-${pkgver}.distro"
  "sunbird-prerelease-${_sunbird_ver}.tar.gz"
)
b2sums=('bfdf89daa9432fb74179608786acdca6ad4193ec093de1e42ae8c69f028d289057ee9e62f67cdae1ac38919595582ec05de7db2b45882cc0255830972c9db752'
        '3387cac4357881620b9b70126c20729756d2621ad2a1c4cf024a3d5a94b4998ade5ae67d03a85b4378c09753a75b0e8bd4567663cdb991d89ed9fce0d49b4c7d'
        '9dad35d859486784d89919d58f8046fcd4ed194355b4c4da911b1f566e9844a28ff9f6344862e654ae7f6e95c5619c9e5d4b3fc00f818c73a97e3f7c946c43e9'
        '80d5a1f7869a7888840700a6ca1fcaf04a67f9b4d1be2584bc7f41f72957b27d709bfc579aafc2cac952ba795bece29b0b5f084fae44fe05572afce88f1a11f2'
        '95555fe650769f6584dcd46ff26ac33c33cc0178ee126a1eaa82ef5ca99b127ec74b95b050a6058c2dc48c099aaa787c7377c63575114ad2603a708c5f0d64d7'
        'e6dfe50ee141945038d6cc9a7530363ff4210538efceb7424e1733a8df75b728bd3b9a7d31d4e21c4db3fc66e73675598e3412acbd242aaf1337e3ae621da777')

prepare() {
  cd "${srcdir}"

  rm -rf -- "app" "sunbird" "icons"
  mkdir -p -- "app" "sunbird" "icons"

  (
    set -o pipefail
    brotli -dc -- "${_pkgname}-${pkgver}.distro" | tar -x -C "app" --strip-components=1 files
  )

  tar -xzf "sunbird-prerelease-${_sunbird_ver}.tar.gz" -C "sunbird" \
    "plugins/libphoenix-linux-x86_64.so" \
    "version.json"

  mv -- "app/share/doc/discord-phoenix/ThirdPartyNotices.html" "ThirdPartyNotices.html"
  rm -rf -- "app/share"

  # Asynchronously scale master 512px icon into smaller hicolor buckets
  local -a _pids=()
  local -i _size
  for _size in "${_icon_sizes[@]}"; do
    magick "com.discord.libdiscord-512.png" -resize "${_size}x${_size}" -strip "PNG32:icons/icon-${_size}.png" &
    _pids+=("$!")
  done

  local _pid
  for _pid in "${_pids[@]}"; do
    wait "${_pid}"
  done
}

check() {
  cd "${srcdir}"

  desktop-file-validate "discord-phoenix.desktop"
  bash -n "sunbird-launcher.sh"

  grep -qE '"loader":[[:space:]]*"'"${_sunbird_ver//./\\.}"'"' "sunbird/version.json" || {
    printf >&2 "Assertion failed: Sunbird loader mismatch in version.json (expected %s)\n" "${_sunbird_ver}"
    return 1
  }

  local -a _executables=(
    "app/bin/discord-phoenix"
    "app/lib/discord-phoenix/discord-desktop-crash-handler"
    "app/lib/discord-phoenix/discord-openh264-helper"
    "app/lib/discord-phoenix/discord_media"
    "app/lib/discord-phoenix/video-codec-probe"
    "app/lib/discord-phoenix/modules/discord_cef-0/discord_cef/discord-phoenix-cef-helper"
  )
  local -a _payloads=(
    "app/lib/discord-phoenix/libdiscord_media_core.so"
    "app/lib/discord-phoenix/modules/discord_cef-0/discord_cef/libcef.so"
    "ThirdPartyNotices.html"
    "sunbird/plugins/libphoenix-linux-x86_64.so"
    "sunbird-LICENSE-${_sunbird_rev}"
    "sunbird-launcher.sh"
    "com.discord.libdiscord-512.png"
  )

  local _bin
  for _bin in "${_executables[@]}"; do
    [[ -x "${_bin}" ]] || {
      printf >&2 "Assertion failed: executable binary missing or non-executable: %s\n" "${_bin}"
      return 1
    }
  done

  local _payload
  for _payload in "${_payloads[@]}"; do
    [[ -s "${_payload}" ]] || {
      printf >&2 "Assertion failed: critical payload missing or zero-sized: %s\n" "${_payload}"
      return 1
    }
  done

  local -i _size
  for _size in "${_icon_sizes[@]}"; do
    [[ -s "icons/icon-${_size}.png" ]] || {
      printf >&2 "Assertion failed: missing generated icon: icons/icon-%d.png\n" "${_size}"
      return 1
    }
  done
}

package() {
  cd "${srcdir}"

  install -dm755 "${pkgdir}/opt/${_pkgname}" "${pkgdir}/usr/bin"

  # Application bundle
  cp -dr --preserve=mode,timestamps app/. "${pkgdir}/opt/${_pkgname}/"

  # Single-pass permission normalization for directories and shared objects
  find "${pkgdir}/opt/${_pkgname}" \
    -type d -exec chmod 755 -- {} + \
    -o -type f -name '*.so*' -exec chmod 755 -- {} +

  # Sunbird preload runtime and launcher wrapper
  install -Dm755 "sunbird/plugins/libphoenix-linux-x86_64.so" "${pkgdir}/opt/${_pkgname}/lib/libphoenix.so"
  install -Dm755 "sunbird-launcher.sh" "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop integration (matched on Wayland by com.discord.libdiscord app_id)
  install -Dm644 "discord-phoenix.desktop" "${pkgdir}/usr/share/applications/com.discord.libdiscord.desktop"

  # Standard hicolor icons scaled from master 512px asset
  local -i _size
  for _size in "${_icon_sizes[@]}"; do
    install -Dm644 "icons/icon-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/com.discord.libdiscord.png"
  done
  install -Dm644 "com.discord.libdiscord-512.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/com.discord.libdiscord.png"

  # Licenses
  install -Dm644 "ThirdPartyNotices.html" "${pkgdir}/usr/share/licenses/${pkgname}/ThirdPartyNotices.html"
  install -Dm644 "sunbird-LICENSE-${_sunbird_rev}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-EUPL-1.2"
}
