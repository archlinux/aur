# Maintainer: Gaou Piou <i.am.piou@gmail.com>

pkgname=drops-cursor-theme
pkgver=2026.06.05.200310
pkgrel=3
_pkgid=2330173
pkgdesc="Drop cursor themes by Moyash (14 colour variants), Xcursor sizes 16-96px plus GNOME Shell 50 scalable cursors"
arch=('any')
url="https://www.gnome-look.org/p/${_pkgid}"
license=('GPL-3.0-or-later')
depends=()
makedepends=('curl' 'jq' 'perl' 'python' 'python-pillow' 'unzip')
options=('!strip' '!docs' '!debug')
source=('xcursor-to-scalable.py')
sha256sums=('6271e74c4209660e7a26ef41eaf96a74a90a97dc48f309ebd3048794c5681b12')

pkgver() {
  local json timestamp
  json=$(curl -sL "https://www.gnome-look.org/p/${_pkgid}/loadFiles")
  timestamp=$(echo "$json" | jq -r '[.files[]] | sort_by(.updated_timestamp) | last | .updated_timestamp')
  date -d"$timestamp" +%Y.%m.%d.%H%M%S
}

prepare() {
  local active_files sorted_files download_url filename
  active_files=$(curl -Lsf "https://www.gnome-look.org/p/${_pkgid}/loadFiles" | \
    jq -r '.files[] | select(.active == "1")')
  sorted_files=$(echo "$active_files" | jq -s 'sort_by(.updated_timestamp)')

  while IFS= read -r file; do
    download_url=$(echo "$file" | perl -pe 's/\%(\w\w)/chr hex $1/ge')
    filename=$(basename "$download_url")
    if [[ -f "$filename" ]]; then
      echo "$filename already downloaded"
      continue
    fi
    echo "downloading $filename"
    if ! curl -Lsf "$download_url" -o "$filename"; then
      echo "failed to download $filename, retrying in 7 minutes..."
      sleep 420
      curl -Lf "$download_url" -o "$filename"
    fi
    sleep 10
  done < <(echo "$sorted_files" | jq -r '.[].url')
}

build() {
  for f in *.zip; do
    [[ -f "$f" ]] || continue
    unzip -o "$f"
  done
  rm -f ./*.zip

  # Add the intermediate Xcursor sizes (16-96px) and generate cursors_scalable/
  # (SVG): GNOME Shell 50+ only loads that, Xcursor-only themes fall back to Adwaita
  find "$srcdir" -mindepth 2 -maxdepth 2 -type d -exec test -d {}/cursors \; -print0 |
    xargs -0 python3 -I "$srcdir/xcursor-to-scalable.py"
}

package() {
  install -dm755 "$pkgdir/usr/share/icons"
  find "$srcdir" -mindepth 2 -maxdepth 2 -type d \
    -exec cp -dr --no-preserve=ownership {} "$pkgdir/usr/share/icons/" \;

  # Upstream metadata is inconsistent: quoted Inherits values, cursor.theme
  # inheriting itself, and missing for some variants. index.theme is what
  # libXcursor/GTK read, so keep only a cleaned-up one.
  local theme
  for theme in "$pkgdir"/usr/share/icons/Drop-*; do
    rm -f "$theme/cursor.theme"
    sed -i -E 's/^([A-Za-z]+)="(.*)"\r?$/\1=\2/; s/\r$//' "$theme/index.theme"
  done
  chmod 644 "$pkgdir"/usr/share/icons/Drop-*/index.theme
}
