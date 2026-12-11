# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=mycel
_appid=dev.getmycel.mycel
_tag=v0.1.0
# The libraries (the app's `core` submodule) at the commit v0.1.0 points to.
_core=02fba8b6e4ee4449986710e812638fc32a21b2c4
_nsh=0.9.0
_nshvue=v0.1.4
# Mycel restarted its version numbers at 0.1.0 with the native (NSH) app.
epoch=1
pkgver=0.1.0
pkgrel=1
pkgdesc="A Typst-native workspace for notes and documents"
arch=('x86_64')
url="https://github.com/getmycel/mycel"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'fontconfig'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'harfbuzz'
  'hicolor-icon-theme'
  'libgcc'
  'pango'
)
makedepends=('bun' 'cargo' 'git')
optdepends=(
  'xdg-desktop-portal-kde: native file dialogs on KDE Plasma'
  'xdg-desktop-portal-gnome: native file dialogs on GNOME'
  'xdg-desktop-portal-gtk: file dialogs on other desktops'
)
# No debug package: it builds every crate (Typst, the GTK bindings) with
# debuginfo=2, which costs a lot of memory, mostly at link time.
options=('!lto' '!debug')
# Native Shell (the app's toolkit) and nsh-vue (its .vue compiler) are build
# tools only: both stay in $srcdir.
source=("mycel::git+${url}.git#tag=${_tag}"
        "mycel-core::git+https://github.com/getmycel/mycel-core.git#commit=${_core}"
        "nsh-${_nsh}.tar.gz::https://github.com/longbridge/nsh/releases/download/v${_nsh}/nsh-linux-x86_64.tar.gz"
        "nsh-vue::git+https://github.com/Snoozyman/nsh-vue.git#tag=${_nshvue}")
noextract=("nsh-${_nsh}.tar.gz")
sha256sums=('SKIP'
            'SKIP'
            'd6fd87bed647299bafbe81da9b1f5d65a035e4c8af420a237c285cbd632cd200'
            'SKIP')

_env() {
  export RUSTUP_TOOLCHAIN=stable
  export NSH_HOME="${srcdir}/nsh-home"
  export PATH="${NSH_HOME}/bin:${srcdir}/tools/bin:${PATH}"
}

prepare() {
  _env
  rm -rf "${NSH_HOME}"
  mkdir -p "${NSH_HOME}"
  bsdtar -xf "nsh-${_nsh}.tar.gz" -C "${NSH_HOME}" --strip-components=1

  cd mycel
  git submodule init core
  git config submodule.core.url "${srcdir}/mycel-core"
  git -c protocol.file.allow=always submodule update core

  cargo fetch --locked --manifest-path apps/desktop/ext/mycel-native/Cargo.toml
  cargo fetch --locked --manifest-path "${srcdir}/nsh-vue/compiler/Cargo.toml"
  # Typst's default fonts (from the cargo registry) and the font store (CTAN).
  bun run fonts
}

build() {
  _env
  cargo install --locked --offline --root "${srcdir}/tools" \
    --path "${srcdir}/nsh-vue/compiler" nsh-vue

  cd mycel/apps/desktop
  # A missing font store fails the build instead of shipping without it.
  MYCEL_REQUIRE_FONT_STORE=1 nsh-vue package --target linux --format deb
}

package() {
  cd mycel/apps/desktop/.nsh/out
  local deb
  deb=$(echo mycel_*_amd64.deb)
  bsdtar -xOf "${deb}" data.tar.gz | bsdtar -xf - -C "${pkgdir}"
  chown -R root:root "${pkgdir}/usr"

  # pacman updates the app: without its update configuration the app
  # never looks for (or offers) a newer release.
  rm "${pkgdir}/usr/lib/${_appid}/nsh/assets/nsh-updater.json"
  ln -s Mycel "${pkgdir}/usr/bin/mycel"

  # nsh's packages have no MIME type for .mycel (shared-mime-info only knows
  # text/vnd.typst) and no thumbnailer.
  cd "${srcdir}/mycel"
  install -Dm644 apps/desktop-mobile/src-tauri/linux/mycel-mime.xml \
    "${pkgdir}/usr/share/mime/packages/mycel.xml"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/thumbnailers/mycel.thumbnailer" <<'EOF'
[Thumbnailer Entry]
TryExec=Mycel
Exec=Mycel --thumbnail %i %o %s
MimeType=application/vnd.mycel+zip;
EOF

  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
