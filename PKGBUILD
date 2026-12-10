# Maintainer: Josef Vybihal <https://gitlab.com/vybihal>
pkgname=chrome-profile-selector
pkgver=0.7.0
pkgrel=1
pkgdesc="Interactive rofi-based Google Chrome profile selector using --profile-email"
arch=('any')
url="https://gitlab.com/vybihal/chrome-profile-selector"
license=('Unlicense')
depends=(
    'python'
    'rofi'
)
makedepends=(
    'git'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    'python-pytest'
)
optdepends=(
    'google-chrome: default Google Chrome browser binary'
    'niri: per-profile workspace placement on the Niri Wayland compositor'
    'libnotify: desktop error and clipboard notifications (notify-send)'
    'wl-clipboard: copy URL shortcut on Wayland (wl-copy)'
    'xclip: copy URL shortcut on X11'
    'xsel: alternative copy URL shortcut on X11'
    'xdg-utils: register as default browser via xdg-settings/xdg-mime'
)
install="${pkgname}.install"
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "${pkgname}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${pkgname}"
    pytest
}

package() {
    cd "${pkgname}"
    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 config.schema.json \
        "${pkgdir}/usr/share/${pkgname}/config.schema.json"

    sed "s|^#:schema \\./config\\.schema\\.json$|#:schema /usr/share/${pkgname}/config.schema.json|" \
        config.example.toml | install -Dm644 /dev/stdin \
        "${pkgdir}/usr/share/doc/${pkgname}/config.example.toml"

    install -Dm644 README.md \
        "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=Chrome Profile Selector
GenericName=Web Browser Profile Selector
Comment=Choose which Google Chrome profile opens external URLs via rofi
Exec=/usr/bin/chrome-profile-selector -- %U
Icon=google-chrome
Terminal=false
Categories=Network;WebBrowser;
MimeType=x-scheme-handler/http;x-scheme-handler/https;text/html;application/xhtml+xml;
StartupNotify=false
EOF
}
