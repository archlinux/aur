# Maintainer: Selene0623 <24740306+Selene0623@users.noreply.github.com>

_pkgname=IrateGoose
pkgname=irate_goose-bin
pkgver=1.3.0
pkgrel=4
pkgdesc="GUI to configure virtual surround sound capabilities of PipeWire (prebuilt release binary)"
arch=('x86_64')
url="https://github.com/Barafu/IrateGoose"
license=('MIT')
depends=('pipewire' 'libdbus' 'xdg-desktop-portal' 'gtk3' 'libx11' 'libxcb')
makedepends=('curl' 'python')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip')

# The GitHub release has no source tarball asset and the binary carries no
# checksum sidecar. Resolve the latest release tag in pkgver(), then fetch the
# matching binary + tag archive in prepare() and verify the binary against the
# release asset's published sha256 digest (same API response as the release page).
source=()
sha256sums=()

pkgver() {
  local latest
  latest=$(curl -fsSL "https://api.github.com/repos/Barafu/${_pkgname}/releases/latest" 2>/dev/null \
    | python -c "import sys,json; print(json.load(sys.stdin)['tag_name'].lstrip('v'))" 2>/dev/null)
  printf '%s\n' "${latest:-$pkgver}"
}

prepare() {
  local tag="v${pkgver}"
  local api="https://api.github.com/repos/Barafu/${_pkgname}/releases/tags/${tag}"
  local meta url digest src_archive

  meta=$(curl -fsSL "$api" | python -c '
import json, sys
rel = json.load(sys.stdin)
for a in rel.get("assets", []):
    if a.get("name") == "irate_goose":
        print(a["browser_download_url"])
        print((a.get("digest") or "").replace("sha256:", "").strip())
        break
' 2>/dev/null) || return 1
  url=$(printf '%s\n' "$meta" | sed -n '1p')
  digest=$(printf '%s\n' "$meta" | sed -n '2p')
  if [[ -z "$url" || -z "$digest" ]]; then
    echo "error: could not resolve irate_goose asset or sha256 digest for $tag" >&2
    return 1
  fi

  local bin="${srcdir}/${pkgname}-${pkgver}"
  if [[ ! -f "$bin" ]]; then
    curl -fL --retry 3 -o "$bin.part" "$url"
    mv "$bin.part" "$bin"
  fi
  echo "$digest  $bin" | sha256sum -c -

  src_archive="${srcdir}/${_pkgname}-${pkgver}.tar.gz"
  if [[ ! -f "$src_archive" ]]; then
    curl -fL --retry 3 -o "$src_archive.part" "https://github.com/Barafu/${_pkgname}/archive/${tag}.tar.gz"
    mv "$src_archive.part" "$src_archive"
  fi
  bsdtar -xf "$src_archive" -C "$srcdir"
}

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" \
    "${pkgdir}/usr/bin/irate_goose"

  local _src="${srcdir}/${_pkgname}-${pkgver}"

  install -dm755 "${pkgdir}/usr/share/applications"
  sed -e "s|{EXEC}|/usr/bin/irate_goose|g" \
      -e "s|{VERSION}|${pkgver}|g" \
      -e "s|^Icon=.*|Icon=irate_goose|g" \
    "${_src}/data/barafu-irategoose.desktop.template" \
    > "${pkgdir}/usr/share/applications/irate_goose.desktop"

  install -Dm644 "${_src}/data/dev.barafu_albino.irate-goose.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/dev.barafu_albino.irate-goose.appdata.xml"

  install -Dm644 "${_src}/data/IrateGoose256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/irate_goose.png"

  install -Dm644 "${_src}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
