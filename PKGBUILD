# Maintainer: Gaou Piou <i.am.piou@gmail.com>
#
# Upstream: MurKit's reworked TheDot (SVG redraw, listing 1244392), based on the
# original TheDOT by buda (https://www.gnome-look.org/p/999763, v0.3, 2015).

pkgname=thedot-cursor-theme
pkgver=1.0
pkgrel=1
_pkgid=1244392
# Extra Xcursor sizes (upstream ships 24/32/48/64/96/128). 22 is for
# gtk-cursor-theme-size=22; the others cover other common non-standard sizes.
_extra_sizes=16,20,22,28,36,40
pkgdesc="Mouse cursor theme made of circles (Dark/Light/Transparent), with extra Xcursor sizes (incl. 22px) and a scalable SVG tree for GNOME 50+"
arch=('any')
url="https://www.gnome-look.org/p/${_pkgid}"
license=('MIT') # listing is tagged mit-license; no license file ships in the tarballs
depends=()
makedepends=('curl' 'jq' 'perl' 'python' 'python-numpy' 'python-pillow')
options=('!strip' '!docs' '!debug')
install=thedot-cursor-theme.install
source=('xcursor-add-sizes.py'
        'xcursor-to-scalable.py')
sha256sums=('6e1cbbcbe985f13a077b380944646e6467e3fba6ba6e89ffa691372f0982433f'
            '94b535771dcfe40ec606295f5929cbbcb9cd309dff4c1e4d7c9a7c4babf20798')

_linux_files() {
  curl -Lsf "https://www.gnome-look.org/p/${_pkgid}/loadFiles" | \
    jq -c '[.files[] | select(.active == "1" and (.name | endswith(".tar.gz")))] | sort_by(.updated_timestamp)'
}

pkgver() {
  # version field of the Linux tarballs ("1.0"); the 1.1 macOS/Windows zips are ignored
  _linux_files | jq -r "last | .version"
}

prepare() {
  local download_url filename
  while IFS= read -r url; do
    download_url=$(echo "$url" | perl -pe 's/\%(\w\w)/chr hex $1/ge')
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
  done < <(_linux_files | jq -r '.[].url')
}

build() {
  local f
  for f in TheDot-*.tar.gz; do
    tar -xzf "$f"
  done
  rm -f ./TheDot-*.tar.gz

  local themes=()
  while IFS= read -r -d '' d; do themes+=("$d"); done < <(
    find "$srcdir" -mindepth 1 -maxdepth 1 -type d -name 'TheDot-*' -print0)

  # SVG tree first (GNOME Shell 50+ only loads cursors_scalable/), from the
  # 128px bitmaps; then add the extra bitmap sizes for X11/older compositors.
  python3 -I "$srcdir/xcursor-to-scalable.py" "${themes[@]}"
  python3 -I "$srcdir/xcursor-add-sizes.py" "$_extra_sizes" "${themes[@]}"
}

package() {
  install -dm755 "$pkgdir/usr/share/icons"
  find "$srcdir" -mindepth 1 -maxdepth 1 -type d -name 'TheDot-*' \
    -exec cp -dr --no-preserve=ownership {} "$pkgdir/usr/share/icons/" \;
}
