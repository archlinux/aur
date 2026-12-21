# Maintainer: MaksSuRitik <makssuharev2006@gmail.com>

pkgname=wuwa-tappo-linux
pkgver=1.0.6
pkgrel=2
pkgdesc="Unofficial native Rust/Wayland Linux port of Wuwa Tappo (Global)"
arch=('x86_64')
url="https://github.com/MaksSuRitik/wuwa-tappo-linux"
license=('MIT' 'LicenseRef-Proprietary')
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'gtk-layer-shell'
  'libsoup3'
  'sqlite'
  'libayatana-appindicator'
  'hicolor-icon-theme'
)
makedepends=(
  'cargo'
  'python'
  'python-brotli'
)
optdepends=(
  'hyprland: native Lua keyboard/mouse/fullscreen hooks without input group'
  'mangowm: native Wayland IPC fullscreen auto-game-mode and cursor tracking'
)
install="${pkgname}.install"
options=('!lto')

source=(
  "${pkgname}-${pkgver}-${pkgrel}.tar.gz::${url}/archive/refs/tags/v${pkgver}-${pkgrel}.tar.gz"
  "WuwaTappo-global_${pkgver}_x64-setup.exe::https://wutheringwaves-wuwatappo.kurogames-global.com/app/913ef0c2-3449-4d82-89cd-cd345f3e749b/WuwaTappo-global_${pkgver}_x64-setup.exe"
)
noextract=("WuwaTappo-global_${pkgver}_x64-setup.exe")
sha256sums=(
  '815539d6b3dd6f509027b6faa7976806e826996f6ef7901cf8c50cfbd9773b84'
  'ed5ea0871b1fca6cc86d41d7fe7e1e85fc7083cb937873669d212754e65ad72c'
)

prepare() {
  cd "${pkgname}-${pkgver}-${pkgrel}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --manifest-path rust/Cargo.toml --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}-${pkgrel}"
  python3 tools/extract_installer.py \
    --installer "${srcdir}/WuwaTappo-global_${pkgver}_x64-setup.exe" \
    --output vendor/original \
    --verify-manifest data/client-source.json
  python3 tools/prepare.py --original vendor/original

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=rust/target
  cargo build --frozen --release --manifest-path rust/Cargo.toml
}

check() {
  cd "${pkgname}-${pkgver}-${pkgrel}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=rust/target
  cargo test --frozen --release --manifest-path rust/Cargo.toml
}

package() {
  cd "${pkgname}-${pkgver}-${pkgrel}"

  install -Dm755 rust/target/release/wuwatappo-linux \
    "${pkgdir}/usr/lib/${pkgname}/bin/wuwatappo-linux"
  install -Dm755 run.sh \
    "${pkgdir}/usr/lib/${pkgname}/run.sh"
  install -Dm644 keyboard.lua mouse.lua fullscreen.lua \
    -t "${pkgdir}/usr/lib/${pkgname}/"

  install -d "${pkgdir}/usr/lib/${pkgname}/data"
  install -Dm644 data/client-source.json data/dict-ru.json data/dict-uk.json \
    data/online-ui.json data/offline-ui-en.json \
    -t "${pkgdir}/usr/lib/${pkgname}/data/"

  install -d "${pkgdir}/usr/lib/${pkgname}/web"
  cp -a web/. "${pkgdir}/usr/lib/${pkgname}/web/"

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${pkgname}" <<'EOF'
#!/bin/sh
exec /usr/lib/wuwa-tappo-linux/run.sh --mode online "$@"
EOF

  install -Dm644 web/app-icon.png \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgname}.png"

  install -Dm644 /dev/stdin \
    "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=Wuwa Tappo Linux
Comment=Wuthering Waves desktop companions with official online services
Comment[uk]=Настільні персонажі Wuthering Waves з онлайн-сервісами Kuro
Comment[ru]=Настольные персонажи Wuthering Waves с онлайн-сервисами Kuro
Exec=/usr/bin/wuwa-tappo-linux
Icon=wuwa-tappo-linux
Terminal=false
Categories=Game;Utility;
Keywords=wuwa;wuthering waves;desktop pet;tappo;
StartupNotify=false
EOF

  install -Dm644 /dev/stdin \
    "${pkgdir}/usr/share/applications/${pkgname}-auth.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Wuwa Tappo Login
Exec=/usr/bin/wuwa-tappo-linux --auth-url=%u
NoDisplay=true
Terminal=false
MimeType=x-scheme-handler/wuwa-buddy;
EOF

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 PROPRIETARY-ASSETS.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/PROPRIETARY-ASSETS.txt"
  install -Dm644 README.md PERFORMANCE.md \
    -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
