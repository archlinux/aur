# Maintainer: SteamedFish <steamedfish@hotmail.com>

pkgname=onair
pkgver=5.9
pkgrel=1
pkgdesc="SDR receiver for digital TV (DVB-T/T2, DVB-S/S2, ATSC), DAB+, FM, DRM, ADS-B, GNSS and DMR"
arch=('x86_64' 'aarch64')
url="https://github.com/adswill/OnAir"
license=('GPL-3.0-or-later')
# codec2 and mbelib are loaded at run time via dlopen (libcodec2.so.1.2 / libmbe.so.1
# are searched in /usr/lib), so the system packages from [extra] are used instead of
# the vendored copies. The two do not conflict with the vendored ones either way:
# the vendored codec2 is installed as a private libcodec2.so.1.2 under /usr/lib/onair
# (merely shadowing the system one at run time), and since 0.2.8 upstream no longer
# bundles mbelib at all (dlopen is the only way). If the system libraries ever prove
# unusable, fall back to the vendored codec2: drop the codec2 depend and remove
# -DDECT2_BUNDLE_CODEC2=OFF below.
# openssl: since 3.8 the app and onair-server link libssl/libcrypto directly
# (Internet TV over https), so it is a hard dependency, not a dlopen'd one.
depends=('ffmpeg' 'glibc' 'libgcc' 'libstdc++' 'glfw' 'hackrf' 'hicolor-icon-theme' 'libusb' 'soapysdr' 'openssl')
makedepends=('cmake' 'pkgconf' 'rust')  # rust: core protocol/FEC/file/net layers are Rust-only since 0.2.8
optdepends=('codec2: FreeDV and M17 speech (dlopened at run time, searched in /usr/lib)'
            'mbelib: DMR/P25/NXDN/dPMR/D-STAR voice (dlopened at run time, searched in /usr/lib)'
            'mbelib-neo: the same voice codecs from the mbelib-neo fork (dlopened at run time; use one of the two)'
            'hamlib: rig control (CAT) over serial or network for transceivers (dlopened at run time)'
            'zenity: file dialogs'
            'ardopcf-bin: external ARDOP TNC for Winlink and ARDOP HF sessions (run it separately; OnAir talks to its 8515/8516 ports)'
            'vara-hf: external VARA HF modem for Winlink HF sessions, run under Wine'
            'speech-dispatcher: "Speak the interface" screen reader (libspeechd.so.2, dlopened at run time; needs a speech engine such as espeak-ng)'
            'soapyrtlsdr: RTL-SDR support through SoapySDR'
            'soapyairspy: Airspy support through SoapySDR'
            'soapysdrplay: SDRplay support through SoapySDR'
            'onair-dra: DRA/DRA+ audio decoder for CDR radio sound (dlopened at run time)'
            'onair-avsplus: AVS+ (Guangdian) video for Chinese DTMB TV, decoded natively (dlopened at run time)'
            'faad2: HE-AAC SBR/PS decoding for DAB/DAB+ (dlopened at run time)'
            'libfdk-aac: xHE-AAC (USAC) decoding for DRM (dlopened at run time)'
            'libxaac-git: Ittiam libxaac USAC decoder for DRM xHE-AAC (dlopened at run time; tried before libfdk-aac; AUR only, no stable package)'
            'liblc3: Auracast (Bluetooth LE Audio broadcast) sound (dlopened at run time)'
            'wireshark-qt: View > Wireshark output (pcapng files and the onair-extcap live capture)'
            'wireshark-cli: tshark, the same Wireshark output without the GUI'
            'alsa-lib: ALSA audio output (dlopened at run time)'
            'libpulse: PulseAudio audio output (dlopened at run time)'
            'jack2: JACK audio output (dlopened at run time; pipewire-jack also provides it)'
            'lame: MP3 recording (dlopened at run time)'
            'exhale: xHE-AAC encoder for DRM transmit (dlopened at run time; the exhale library or the exhale program on PATH; AUR only, no stable package)'
            'vulkan-icd-loader: GPU-accelerated LDPC decoding (dlopened at run time)'
            'rtl-sdr: native RTL-SDR driver (dlopened at run time)'
            'airspy: native Airspy driver (dlopened at run time)'
            'bladerf: native bladeRF driver (dlopened at run time)'
            'libiio: native IIO/PlutoSDR driver (dlopened at run time)'
            'libuhd: native USRP/UHD driver (dlopened at run time)'
            'libsdrplay: native SDRplay driver (dlopened at run time)'
            'limesuite: native LimeSDR / Lime radios driver (dlopened at run time)'
            'airspyhf-git: native Airspy HF+ driver (dlopened at run time; AUR only, no stable package)'
            'libperseus-sdr-git: Microtelecom Perseus HF receiver (dlopened at run time; AUR only, no stable package)'
            'libsecret: store credentials for the plugin store (dlopened at run time)'
            'libac4dec: Dolby AC-4 sound for ATSC 3.0 / some DVB (dlopened at run time from /usr/lib)'
            'faad2-hdc: HD Radio sound (HDC codec, patched FAAD2; dlopened at run time from /usr/lib)'
            'onair-codec-tetra: TETRA voice for clear calls (plugin, notice must be accepted in GUI)')
conflicts=('onair-bin')
source=("$pkgname-$pkgver.tar.gz::https://github.com/adswill/OnAir/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9fb33b64baf7314665141ffe6f5a15fe6faf70c83d45105ac5b89bfebd2a6956')

prepare() {
    # 5.1 changed the GitHub archive top-level directory from
    # OnAir-$pkgver to OnAir-SDR-$pkgver; normalize it so the rest of the
    # PKGBUILD keeps using one path.
    if [[ -d "OnAir-SDR-$pkgver" && ! -e "OnAir-$pkgver" ]]; then
        mv "OnAir-SDR-$pkgver" "OnAir-$pkgver"
    fi
    # The udev-rule / blacklist fix-it hints tell the user to run
    # install-udev-rules.sh, which only exists in the source tree (the official
    # .deb has the same dangling hint). The package already installs
    # 60-onair-sdr.rules and the modprobe blacklists, so reword the hints to
    # reload the installed rules instead (mirrors the .deb postinst).
    # String-based (not a context diff) so it survives upstream churn: 0.2.7
    # touched the lines and 0.2.8 moved the files (app/fixit.cpp ->
    # app/panels/fixit.cpp), breaking the patch each release. Fails loudly if
    # dangling script references remain that we do not know how to rewrite.
    # 4.2.0 added the Help > Hardware page (app/panels/hardware_ui.cpp) with two
    # more of these hints; upstream adds new wording faster than we rewrite it.
    local src="OnAir-$pkgver"
    # 5.1 crash: ui2_shell modeList() builds std::string from tr(m.sub);
    # four built-in modes leave sub null, so guard it (the new UI aborts with
    # "basic_string: construction from null is not valid"). 5.3 rewrote the
    # interface and removed that line, so only patch it when it is present.
    if grep -qF 'const std::string subFull = hid ? std::string() : std::string(tr(m.sub));' "$src/app/ui/ui2_shell.cpp"; then
        sed -i 's/const std::string subFull = hid ? std::string() : std::string(tr(m.sub));/const std::string subFull = (hid || !m.sub) ? std::string() : std::string(tr(m.sub));/' "$src/app/ui/ui2_shell.cpp"
        grep -qF 'const std::string subFull = (hid || !m.sub)' "$src/app/ui/ui2_shell.cpp" || return 1
    fi
    # DVB-S/S2 timing filter non-FMA paths (upstream adswill/OnAir-SDR#1060):
    # target("...no-fma") breaks GCC 16 always_inline intrinsic inlining when
    # global flags enable FMA (-march=native / -march=x86-64-v3). Drop "no-fma"
    # from target() and keep FP contraction off only on those functions via
    # GCC optimize("fp-contract=off") instead of global -mno-fma, so all other
    # code (and the FMA timing paths) keeps FMA. Skip once upstream fixes it.
    local simd="$src/core/src/dvbs/dvbs_simd.h"
    local dsp="$src/core/src/dvbs/dvbs_dsp.cpp"
    if grep -qE '^#define DVBS_AVX512_NOFMA .*no-fma|target\([^)]*no-fma' "$simd" "$dsp"; then
        sed -i '/^#if defined(__clang__)/,/^#endif/ {
            s|^#define DVBS_AVX512_NOFMA "avx512f,avx512vl,no-fma"$|#define DVBS_AVX512_NOFMA "avx512f,avx512vl"\n#define DVBS_NOFMA_OPT __attribute__((optimize("fp-contract=off")))|g
            s|^#define DVBS_AVX512_NOFMA "avx512f,avx512vl"$|#define DVBS_AVX512_NOFMA "avx512f,avx512vl"\n#define DVBS_NOFMA_OPT|g
        }' "$simd"
        sed -i \
            -e 's|__attribute__((target("avx2,no-fma"))) DECT2_SIMD_BODY void dot4Avx2(|__attribute__((target("avx2"))) DVBS_NOFMA_OPT DECT2_SIMD_BODY void dot4Avx2(|g' \
            -e 's|__attribute__((target("avx2,no-fma"))) DECT2_SIMD_BODY void dot2NoFmaAvx2(|__attribute__((target("avx2"))) DVBS_NOFMA_OPT DECT2_SIMD_BODY void dot2NoFmaAvx2(|g' \
            -e 's|__attribute__((target(DVBS_AVX512_NOFMA))) DECT2_SIMD_BODY void dot4Avx512(|__attribute__((target(DVBS_AVX512_NOFMA))) DVBS_NOFMA_OPT DECT2_SIMD_BODY void dot4Avx512(|g' \
            -e 's|__attribute__((target(DVBS_AVX512_NOFMA))) DECT2_SIMD_BODY void dot2NoFmaAvx512(|__attribute__((target(DVBS_AVX512_NOFMA))) DVBS_NOFMA_OPT DECT2_SIMD_BODY void dot2NoFmaAvx512(|g' \
            "$simd"
        sed -i \
            -e 's|__attribute__((target("avx2,no-fma"))) void SymbolTimer::processAvx2(|__attribute__((target("avx2"))) DVBS_NOFMA_OPT void SymbolTimer::processAvx2(|g' \
            -e 's|__attribute__((target(DVBS_AVX512_NOFMA))) void SymbolTimer::processAvx512(|__attribute__((target(DVBS_AVX512_NOFMA))) DVBS_NOFMA_OPT void SymbolTimer::processAvx512(|g' \
            "$dsp"
        if ! grep -q '#define DVBS_NOFMA_OPT' "$simd" || \
           grep -qE '^#define DVBS_AVX512_NOFMA .*no-fma|target\([^)]*no-fma' "$simd" "$dsp" || \
           grep -E 'target\(DVBS_AVX512_NOFMA\)' "$simd" "$dsp" | grep -qv 'DVBS_NOFMA_OPT'; then
            echo 'onair: failed to apply #1060 non-FMA timing filter patch cleanly; upstream changed, please review' >&2
            return 1
        fi
    fi

    grep -rq 'install-udev-rules' "$src/app" "$src/core" --include='*.cpp' --include='*.h' || {
        echo 'onair: no dangling udev-script hints found, nothing to rewrite'
        return 0
    }
    local cmd='sudo udevadm control --reload-rules \&\& sudo udevadm trigger --subsystem-match=usb'
    local f
    while IFS= read -r f; do
        # 5.1 renamed the project to "OnAir SDR"; normalize only the hint
        # lines so the long-standing rewrites below still match.
        sed -i '/install-udev-rules/s/OnAir SDR/OnAir/g' "$f"
        sed -i \
            -e "s|sudo ./install-udev-rules.sh   # in the OnAir folder; then unplug and replug the radio|$cmd   # the onair package already installed the udev rules; then unplug and replug the radio|g" \
            -e "s|Install OnAir's udev rules (install-udev-rules.sh), then unplug and replug the radio.|Reload the udev rules installed by the onair package, then unplug and replug the radio.|g" \
            -e "s|Install the udev rules (install-udev-rules.sh), then unplug and replug the radio.|Reload the udev rules installed by the onair package, then unplug and replug the radio.|g" \
            -e "s|Install the udev rules: run install-udev-rules.sh from the OnAir folder (the .deb package does it for you).|Reload the udev rules installed by the onair package: $cmd.|g" \
            -e "s|Install the udev rules: run install-udev-rules.sh from the OnAir folder (the .deb does it).|Reload the udev rules installed by the onair package ($cmd).|g" \
            -e "s|Or install OnAir's blacklist file (the .deb package does it).|OnAir's blacklist file is already installed by the onair package.|g" \
            -e "s|Install OnAir's blacklist file (the .deb package does it), or run: sudo systemctl restart sdrplay|OnAir's blacklist file is already installed by the onair package; or run: sudo systemctl restart sdrplay|g" \
            -e "s|unplug and replug it after installing OnAir's blacklist file (the .deb does it), or restart the SDRplay API service|unplug and replug it (OnAir's blacklist file is already installed by the onair package), or restart the SDRplay API service|g" \
            -e "s|install OnAir's udev rules (the .deb does it, or run install-udev-rules.sh from the portable folder), then unplug and replug it|reload OnAir's udev rules (already installed by the onair package) with $cmd, then unplug and replug it|g" \
            -e "s|The udev rules (install-udev-rules.sh, done by the .deb) give it|The udev rules (already installed by the onair package) give it|g" \
            -e "s|install the .deb, or run install-udev-rules.sh from the portable folder, then replug the radio|reload the udev rules installed by the onair package ($cmd), then replug the radio|g" \
            -e "s|the .deb or install-udev-rules.sh installs it|the onair package installs it|g" \
            "$f"
    done < <(grep -rl 'install-udev-rules' "$src/app" "$src/core" --include='*.cpp' --include='*.h')
    if ! grep -rq 'install-udev-rules' "$src/app" "$src/core" --include='*.cpp' --include='*.h'; then
        return 0
    fi
    {
        echo 'onair: dangling install-udev-rules.sh references remain after rewrite;'
        echo 'upstream changed the hint strings, the rewrite rules need a review:'
        grep -rn 'install-udev-rules' "$src/app" "$src/core" --include='*.cpp' --include='*.h'
    } >&2
    return 1
}

build() {
    # app/dtmb_ui.cpp passes a runtime fmt string to ImGui::Text (safe: callers
    # pass literals); relax Arch's -Werror=format-security for this build
    export CXXFLAGS="$CXXFLAGS -Wno-error=format-security"
    cmake -B build -S "OnAir-$pkgver" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DDECT2_BUILD_APP=ON \
        -DDECT2_BUILD_TESTS=ON \
        -DDECT2_BUNDLE_CODEC2=OFF \
        -DCMAKE_SKIP_INSTALL_ALL_DEPENDENCY=ON \
        -DONAIR_VERSION="$pkgver" \
        -Wno-dev
    # only the app and the two CLI tools are installed; skip compiling the test
    # suite and benchmarks that DECT2_BUILD_TESTS=ON would otherwise add to `all`
    cmake --build build --target dect2 dect2cli dect2scan
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
