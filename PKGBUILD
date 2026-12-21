# Maintainer: yakuda <yakuda@outlook.de>
pkgname=linuxvr-viewshot
pkgver=1.2.6
pkgrel=1
pkgdesc="Take photos in VR with a hand-frame gesture on Linux (WiVRn / Monado) - OpenXR API layer + desktop app"
# Der OpenXR-Layer ist eine native .so (Rust) -> nicht 'any'
arch=('x86_64')
url="https://github.com/yakuda-stack/LinuxVR-ViewShot"
license=('GPL-3.0-or-later')
# Laufzeit: der Layer braucht libvulkan (dlopen), die App PyQt6.
# xcb-util-cursor & Co: Qt >= 6.5 braucht sie fuer das xcb-Plugin (X11/XWayland).
# python-setproctitle: Name "LinuxVR-ViewShot" im Taskmanager (ginge auch ohne).
# depends=('glibc' 'gcc-libs' 'vulkan-icd-loader'
#          'python' 'python-pyqt6' 'python-setproctitle'
#          'xcb-util-cursor' 'xcb-util-wm' 'xcb-util-image' 'xcb-util-keysyms'
#          'xcb-util-renderutil' 'libxkbcommon-x11')
# Seit der Rust-App (Slint, app/) kein Python mehr: Fenster über winit (Wayland/X11,
# per dlopen), Schrift über fontconfig.
depends=('glibc' 'gcc-libs' 'vulkan-icd-loader' 'fontconfig' 'onnxruntime'
         'wayland' 'libxkbcommon' 'libxkbcommon-x11'
         'libx11' 'libxcursor' 'libxi')
# makedepends=('cargo')
# pkgconf: fontconfig-Bindung der App (yeslogic-fontconfig-sys)
makedepends=('cargo' 'pkgconf' 'cmake' 'clang')
# Kein LTO von makepkg: sonst baut gcc die C-Teile von „ring“ (TLS für ureq) als
# GCC-LTO-Code, und Rusts Linker (rust-lld, Standard seit Rust 1.90) kann den nicht
# lesen → „undefined symbol: ring_core_…“. Rust macht sein eigenes LTO (Cargo.toml).
options=('!lto')
# optdepends=('python-opencv: QR code detection in photos'
#             'python-onnxruntime-cpu: text recognition for the translation (plus "pip install --user rapidocr")'
#             'python-jeepney: desktop screenshot with a key (KDE Plasma)'
#             'spectacle: desktop screenshot with a key (KDE Plasma)'
#             'glib2: move deleted photos to the trash via gio (fallback)'
#             'wl-clipboard: copy from the VR panel when only the background service runs'
#             'ffmpeg: Converter – turn videos into GIFs, desktop GIF (stream camera)'
#             'gst-plugin-pipewire: desktop GIF (stream camera)')
# QR-Codes macht Rust selbst (rqrr), die OCR-Modelle liegen im Paket (source unten).
optdepends=('ffmpeg: Converter and Editor – GIFs/videos (ffmpeg + ffprobe)'
            'spectacle: desktop screenshot (KDE Plasma)'
            'xdg-desktop-portal: file dialogs (open/save)'
            'libglvnd: GPU rendering (Options → General → Rendering)'
            'glib2: move deleted photos to the trash via gio (fallback)'
            'wl-clipboard: copy pictures and text (Wayland)'
            'xclip: copy pictures and text (X11)'
            'gst-plugin-pipewire: desktop GIF (stream camera)'
            'gst-plugins-good: desktop GIF (stream camera)'
            'python: own translation API as a .py snippet (Options → Translation)')
# Git-Tag darf einen Bindestrich haben (v0.5.0-alpha), pkgver nicht
_tag="v${pkgver/_/-}"
# source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
# OCR-Modelle (PP-OCRv6, wie RapidOCR 3.10 / scripts/fetch_ocr.sh) – früher lud sie RapidOCR (Python)
_ocr="https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/v3.10.0/onnx"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz"
        "PP-OCRv6_det_small.onnx::${_ocr}/PP-OCRv6/det/PP-OCRv6_det_small.onnx"
        "ch_ppocr_mobile_v2.0_cls_mobile.onnx::${_ocr}/PP-OCRv4/cls/ch_ppocr_mobile_v2.0_cls_mobile.onnx"
        "PP-OCRv6_rec_small.onnx::${_ocr}/PP-OCRv6/rec/PP-OCRv6_rec_small.onnx")
# Hinweis nach Installation/Update: einmal "Installieren" in der App drücken
install="${pkgname}.install"
# sha256sums=('SKIP')   # vor dem Upload mit  updpkgsums  ersetzen!
sha256sums=('d580cff75394399cc138df7d836818b9d490d1fcb11413cbd493438f652039ea'
            '090f04abcd9d9a7498bc4ebf677e4cb9bdce1fe4197ddb7e529f1ef44e1ff94f'
            'e47acedf663230f8863ff1ab0e64dd2d82b838fceb5957146dab185a89d6215c'
            '6f327246b50388f3c176ae304bd95767ea6dc0c9ae92153ef8cbe210b3c14884')

_srcdir() { echo "LinuxVR-ViewShot-${_tag#v}"; }

prepare() {
    cd "$(_srcdir)"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$(_srcdir)"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # cargo build --frozen --release
    cargo build --frozen --release -p linuxvr-viewshot-layer -p linuxvr-viewshot-daemon -p linuxvr-viewshot-app -p linuxvr-viewshot-steamvr
}

check() {
    cd "$(_srcdir)"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release
}

package() {
    cd "$(_srcdir)"

    # OpenXR-Layer: nur die fertige .so + Manifest-VORLAGE – KEIN systemweites
    # Manifest in /usr/share/openxr! Steam-/Proton-Spiele (VRChat) laufen im
    # Steam-Container und sehen /usr des Systems nicht. Die App kopiert den
    # Layer beim Klick auf "Installieren" nach ~/.local (sieht jedes Spiel) und
    # nach Paket-Updates automatisch (UI/core/layer_install.py).
    # Rust-App: app/src/pages/main_page/install.rs + daemon/src/layer_install.rs
    install -Dm755 target/release/liblinuxvr_viewshot_layer.so \
        "${pkgdir}/usr/lib/${pkgname}/liblinuxvr_viewshot_layer.so"
    # ⚙ Hintergrund-Dienst (uebersetzt ohne offene App) – die App kopiert ihn nach ~/.local
    install -Dm755 target/release/viewshot-daemon \
        "${pkgdir}/usr/lib/${pkgname}/viewshot-daemon"
    install -Dm755 target/release/viewshot-steamvr \
        "${pkgdir}/usr/lib/${pkgname}/viewshot-steamvr"
    install -Dm644 manifest/linuxvr_viewshot.json.in \
        "${pkgdir}/usr/share/${pkgname}/manifest/linuxvr_viewshot.json.in"

    # App nach /usr/share/linuxvr-viewshot/UI (Struktur bleibt, core/paths.py
    # findet Icon & Co. relativ zu sich selbst). Ohne scripts/ erkennt die App,
    # dass sie aus einem Paket kommt (Layer kopieren statt bauen).
    # local app="${pkgdir}/usr/share/${pkgname}/UI"
    # install -Dm644 UI/main.py "${app}/main.py"
    # install -Dm644 UI/starter.py "${app}/starter.py"
    # install -Dm755 UI/start.sh "${app}/start.sh"
    # cp -r UI/core UI/ui UI/assets "${app}/"
    # find "${app}" -name '__pycache__' -type d -exec rm -rf {} + 2>/dev/null || true

    # Launcher (voller Pfad zu starter.py = Platz fuer den Prozessnamen)
    # install -dm755 "${pkgdir}/usr/bin"
    # cat > "${pkgdir}/usr/bin/${pkgname}" << 'LAUNCH'
# #!/usr/bin/env bash
# exec python3 /usr/share/linuxvr-viewshot/UI/starter.py "$@"
# LAUNCH
    # chmod 755 "${pkgdir}/usr/bin/${pkgname}"

    # 🦀 App (Rust/Slint, app/) – ein Programm, kein Python. Liegt in /usr/bin:
    # die App erkennt daran das Paket (Layer aus /usr/lib/linuxvr-viewshot kopieren)
    # und schreibt beim Start app_command.json für den Hintergrund-Dienst.
    install -Dm755 target/release/${pkgname} "${pkgdir}/usr/bin/${pkgname}"

    # 🔤 OCR-Modelle für die Übersetzung (findet daemon/src/ocr.rs find_models)
    local _m
    for _m in PP-OCRv6_det_small.onnx ch_ppocr_mobile_v2.0_cls_mobile.onnx PP-OCRv6_rec_small.onnx; do
        install -Dm644 "${srcdir}/${_m}" "${pkgdir}/usr/share/${pkgname}/ocr-models/${_m}"
    done

    # Desktop-Eintrag + Icon
    sed "s|@START@|${pkgname}|" packaging/${pkgname}.desktop.in > "${srcdir}/${pkgname}.desktop"
    install -Dm644 "${srcdir}/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
    # install -Dm644 UI/assets/${pkgname}.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
    install -Dm644 app/assets/${pkgname}.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

    # Lizenz + Doku
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 README.de.md "${pkgdir}/usr/share/doc/${pkgname}/README.de.md"
    install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
}
