# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=helion-suite-git
_name=helion-suite
pkgver=1.0.0rc73.r0.g760f489
pkgrel=1
pkgdesc='Native GTK office suite with Docs, Sheets, Slides, Notes and the Helion CLI'
arch=('x86_64' 'aarch64')
url="https://github.com/exo273/$_name"
license=('AGPL-3.0-only' 'GPL-3.0-or-later')
depends=(
  'cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'graphene' 'gtk4' 'gtksourceview5'
  'hunspell' 'libadwaita' 'libgcc' 'libglvnd' 'libsoup3' 'pango' 'webkitgtk-6.0'
)
makedepends=('cargo' 'desktop-file-utils' 'git')
checkdepends=('poppler' 'ttf-liberation')
optdepends=(
  'cups: printing from the command line'
  'graphviz: rendering diagrams in Notes'
  'gvfs: WebDAV and Nextcloud access'
  'hunspell-dictionary: spell checking in additional languages'
  'ttf-liberation: font metrics compatible with common Microsoft Office fonts'
)
provides=("$_name=$pkgver" helion-{docs,sheets,slides,notes,cli})
conflicts=("$_name" helion-{docs,sheets,slides,notes,cli})
options=('!debug')
source=("$_name::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  # Ignore imported tags such as docs/v1.0.0-rc.58. Keep RCs below the final release.
  git describe --tags --long --match 'v[0-9]*' |
    sed -E 's/^v//;s/-rc\./rc/;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

prepare() {
  cd "$_name"
  # Reuse the first-run template import with the system data directory.
  sed -i -e 's|Path::new("/\.flatpak-info")\.is_file()|Path::new("/usr/share/helion-slides").is_dir()|' \
         -e 's|/app/share/helion-slides/|/usr/share/helion-slides/|g' apps/slides/src/main.rs

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$_name"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --frozen --release --target-dir target --workspace --exclude helion-installer
}

check() {
  cd "$_name"
  # The smoke test deliberately triggers errors. Show the log only on failure.
  if ! HELION_BIN="$PWD/target/release/helion" bash tools/test-cli.sh > "$srcdir/test-cli.log" 2>&1; then
    cat "$srcdir/test-cli.log" >&2
    return 1
  fi
}

package() {
  cd "$_name"
  local lib="$pkgdir/usr/lib/$_name" share="$pkgdir/usr/share"
  local app bin id mime

  # The CLI finds its siblings by real path. Notes and Slides use adjacent web assets.
  install -d "$pkgdir/usr/bin" "$lib/engines" "$share/applications"
  for bin in helion helion-{docs,sheets,slides,notes}; do
    install -m755 "target/release/$bin" "$lib/$bin"
    ln -s "../lib/$_name/$bin" "$pkgdir/usr/bin/$bin"
  done
  diff -qr apps/{notes,slides}/engines/assets
  cp -r apps/notes/engines/assets "$lib/engines/"

  for app in docs sheets slides notes; do
    id="io.github.exo273.Helion${app^}"
    install -Dm644 "apps/$app/helion-$app.svg" "$share/icons/hicolor/scalable/apps/$id.svg"
    if [[ -f "apps/$app/helion-$app.desktop" ]]; then
      install -m644 "apps/$app/helion-$app.desktop" "$share/applications/$id.desktop"
    else
      # Extract the desktop entry without running the per-user installer.
      sed -n '/^\[Desktop Entry\]$/,/^DESKTOP$/p' "apps/$app/instalar.sh" |
        sed -e '/^DESKTOP$/d' -e "s|\"\$bin\"|helion-$app|g" -e "s|\$id|$id|g" \
        > "$share/applications/$id.desktop"
    fi
    desktop-file-validate "$share/applications/$id.desktop"
  done

  install -d "$share/mime/packages"
  mime="$share/mime/packages/io.github.exo273.HelionSlides.xml"
  sed -n '/^<?xml /,/^MIME$/{ /^MIME$/!p; }' apps/slides/instalar.sh > "$mime"
  grep -q 'application/x-helion-slides' "$mime"
  install -Dm644 -t "$share/helion-slides" apps/slides/assets/*.mslide
  install -Dm644 -t "$share/doc/$_name" README.md docs/CLI.md apps/docs/Bienvenida.docx

  # Preserve the relative paths in the upstream license inventories.
  install -d "$share/licenses/$pkgname"
  cp -r --parents LICENSE THIRD_PARTY_NOTICES.md third-party \
    core/dictionaries/{COPYING,README.md} \
    apps/{docs,sheets,slides,notes}/{THIRD_PARTY_NOTICES.md,third-party} \
    apps/docs/fixtures/LICENSE-python-docx apps/notes/icons/LICENSE-Lucide \
    apps/sheets/vendor/{ironcalc,ironcalc_base}/LICENSE-* \
    apps/sheets/vendor/ironcalc_base/THIRD-PARTY-NOTICES.md \
    apps/slides/assets/LICENSE-python-pptx apps/{notes,slides}/engines/licenses \
    "$share/licenses/$pkgname/"
}
