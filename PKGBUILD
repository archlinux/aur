# Maintainer: Mathieu Virbel <mat@txzone.net>

pkgname=greywatch
pkgver=0.5.0
pkgrel=1
pkgdesc='Records the commands, file changes, network connections and prompts of AI coding agents'
arch=('x86_64')
url='https://github.com/GreyhavenHQ/greywatch'
license=('Apache-2.0 AND MIT AND (BSD-2-Clause OR GPL-2.0-only)')
depends=(
  'ca-certificates'
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'nftables'
  'nss'
  'polkit'
  'webkit2gtk-4.1'
)
makedepends=('cargo' 'go' 'nodejs' 'npm')
backup=('etc/greywatch/mitm-bypass.txt')
options=('!debug' '!lto')
install=greywatch.install
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  'greywatch.sysusers'
)
sha256sums=('08ccaa63cd9efe752ac259c8ed4ddb72955b707c59a3d595550b748e8563094b'
            '7fcfe50eeb316e1fd80c610077900e689756b69019797f14e54dcbc7bde88940')

_env() {
  export GOPATH="${srcdir}/gopath" GOFLAGS='-mod=readonly -modcacherw' CGO_ENABLED=0
  export CARGO_HOME="${srcdir}/cargo" RUSTUP_TOOLCHAIN=stable
  export npm_config_cache="${srcdir}/npm"
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}=/usr/src/${pkgname}"
}

prepare() {
  _env
  cd "${pkgname}-${pkgver}"
  go mod download
  cd app
  npm ci --no-audit --no-fund --ignore-scripts
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  _env
  cd "${pkgname}-${pkgver}"
  local bin
  for bin in greywatchd greywatchctl; do
    go build -C greywall -trimpath -ldflags "-s -w -X main.version=${pkgver}" \
      -o "${srcdir}/out/${bin}" "./linux/cmd/${bin}"
  done

  cd app
  scripts/build-helper.sh '' "${pkgver}"
  VITE_GREYWATCH_VERSION="${pkgver}" npm run tauri build -- \
    --ci --no-bundle --config "{\"version\":\"${pkgver}\"}" -- --frozen
}

package() {
  install -Dm644 greywatch.sysusers "${pkgdir}/usr/lib/sysusers.d/greywatch.conf"
  install -Dm755 -t "${pkgdir}/usr/bin" out/greywatchd out/greywatchctl

  cd "${pkgname}-${pkgver}"
  install -Dm755 app/src-tauri/target/release/greywatch-app "${pkgdir}/usr/bin/greywatch-app"
  install -Dm755 app/src-tauri/binaries/greywatch-ai-* "${pkgdir}/usr/bin/greywatch-ai"

  local p=greywall/linux/packaging icons="${pkgdir}/usr/share/icons/hicolor"
  install -Dm644 -t "${pkgdir}/usr/lib/systemd/system" "${p}/greywatchd.service"
  install -Dm644 -t "${pkgdir}/usr/share/polkit-1/actions" "${p}/co.greywatch.local.policy"
  install -Dm644 -t "${pkgdir}/etc/greywatch" "${p}/mitm-bypass.txt"
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" "${p}/greywatchd.json.example"
  install -Dm644 -t "${pkgdir}/usr/share/applications" "${p}/greywatch.desktop"
  install -Dm644 "${p}/greywatch-tray-autostart.desktop" "${pkgdir}/etc/xdg/autostart/greywatch-app-tray.desktop"
  install -Dm644 app/src-tauri/icons/32x32.png "${icons}/32x32/apps/greywatch-app.png"
  install -Dm644 app/src-tauri/icons/128x128.png "${icons}/128x128/apps/greywatch-app.png"
  install -Dm644 app/src-tauri/icons/128x128@2x.png "${icons}/256x256/apps/greywatch-app.png"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE NOTICE THIRD-PARTY-LICENSES.txt
}
