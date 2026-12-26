# Maintainer: Peter Jackson <pete@peteonrails.com>
#
# Choosing variants
# -----------------
# The release ships one binary per CPU tier and GPU runtime, about 914 MB on
# x86_64. This PKGBUILD downloads only what the build machine uses:
#   - the CPU build for this CPU (avx512, avx2 or baseline);
#   - baseline and the generic GGUF worker, so a default can always run,
#     even when the package is installed on a different CPU;
#   - vulkan, the GPU path for Whisper and every GGUF model;
#   - the variant /usr/bin/voxtype runs now, so an upgrade keeps it;
#   - every variant asked for in an earlier build, as recorded in
#     /usr/lib/voxtype/package-variants.
# Add variants with VOXTYPE_VARIANTS, a comma or space separated list:
#   VOXTYPE_VARIANTS=onnx-cuda-13 makepkg -si
#   VOXTYPE_VARIANTS=onnx-migraphx yay -S --rebuild voxtype-bin-rc
#   VOXTYPE_VARIANTS=onnx-migraphx paru -S --rebuild voxtype-bin-rc
# Names (x86_64): baseline avx2 avx512 vulkan onnx-avx2 onnx-avx512
# onnx-cuda-12 onnx-cuda-13 onnx-migraphx. aarch64: cpu onnx.
# "all" downloads every variant, as voxtype-bin did before 1.2.1. "default"
# forgets the variants asked for in earlier builds.
#
# Repackagers and build farms must set VOXTYPE_VARIANTS=all: the selection
# reads the machine that builds the package. A clean chroot (makechrootpkg,
# pkgctl build, paru --chroot) passes no environment and cannot see
# /usr/bin/voxtype, so it builds the default set; voxtype-bin-rc.install then
# warns if that drops the backend in use.
#
# Maintainers: generate .SRCINFO with
#   VOXTYPE_VARIANTS=all makepkg --printsrcinfo > .SRCINFO
# and fill checksums with scripts/aur-fill-sums.sh from the voxtype repo,
# which reads the release's CI-signed SHA256SUMS.txt. updpkgsums only sees
# the selected variants and cannot fill the _vt_assets_<arch> tables.
pkgname=voxtype-bin-rc
pkgver=1.4.2.rc3
pkgrel=1
pkgdesc="Push-to-talk voice-to-text for Linux (pre-built release candidate binaries)"
arch=('x86_64' 'aarch64')
url="https://voxtype.io"
license=('MIT')
depends=(
    'alsa-lib'
    'curl'
    'glibc'
    'libgcc'
    'libstdc++'
)
# The GGUF worker beside the vulkan and every x86_64 ONNX binary is built with
# Vulkan and links libvulkan.so.1, so it cannot start without the loader, even
# when gguf_backend = "auto" ends up on the CPU. New in 1.2.0. aarch64 ships
# CPU-only workers and does not need it.
depends_x86_64=(
    'vulkan-icd-loader'
)
optdepends=(
    'wtype: keyboard simulation for Wayland (recommended, best CJK support)'
    'dotool: keyboard simulation with layout support (KDE/GNOME compatible)'
    'ydotool: keyboard simulation fallback (X11/TTY support)'
    'wl-clipboard: clipboard support'
    'libnotify: desktop notifications'
    'pipewire: audio server (recommended)'
    'pipewire-alsa: ALSA compatibility for PipeWire (required if using PipeWire)'
    'pulseaudio: audio server (alternative to PipeWire)'
    'cuda: GPU acceleration via CUDA 13 for ONNX engines (NVIDIA GPUs, requires driver 580+)'
    'cuda12.6: GPU acceleration via CUDA 12 for ONNX engines (older NVIDIA setups)'
    'rocm-hip-runtime: ROCm runtime (required by migraphx)'
    'migraphx: AMD GPU graph optimization for the MIGraphX execution provider, required for AMD GPU acceleration on ONNX engines'
    'ollama: local AI summarization for meeting mode'
    'gtk4-layer-shell: runtime for the GTK4 on-screen mic visualizer (voxtype-osd-gtk4)'
    'gtk4: the meeting window on desktops without Quickshell (voxtype-meetings-gtk4)'
    'quickshell: Quickshell-based OSD frontend (opt in via [osd] frontend = "quickshell")'
)
# aarch64 has no GPU-accelerated binary variant yet (#547 tracks it): no
# mainstream consumer arm64 Vulkan/CUDA/ROCm hardware to build and test
# against. Don't advertise optdepends that can't do anything on this arch.
optdepends_aarch64=(
    'wtype: keyboard simulation for Wayland (recommended, best CJK support)'
    'dotool: keyboard simulation with layout support (KDE/GNOME compatible)'
    'ydotool: keyboard simulation fallback (X11/TTY support)'
    'wl-clipboard: clipboard support'
    'libnotify: desktop notifications'
    'pipewire: audio server (recommended)'
    'pipewire-alsa: ALSA compatibility for PipeWire (required if using PipeWire)'
    'pulseaudio: audio server (alternative to PipeWire)'
    'ollama: local AI summarization for meeting mode'
    'gtk4-layer-shell: runtime for the GTK4 on-screen mic visualizer (voxtype-osd-gtk4)'
    'gtk4: the meeting window on desktops without Quickshell (voxtype-meetings-gtk4)'
    'quickshell: Quickshell-based OSD frontend (opt in via [osd] frontend = "quickshell")'
)
provides=('voxtype')
conflicts=('voxtype' 'voxtype-bin')
backup=('etc/voxtype/config.toml')
install=voxtype-bin-rc.install
validpgpkeys=(
    # Peter Jackson's offline maintainer primary. Signed binary .asc files
    # through v0.7.4 (and was used to cross-sign the CI signing primary
    # below). Existing voxtype-bin users have this key in their local
    # keyring from v0.6.x installs, so keep it listed so old assets verify.
    'E79F5BAF8CD51A806AA27DBB7DA2709247D75BC6'
    # Voxtype CI release signing primary (cross-signed by E79F5BAF...).
    # Lives in CI secrets; signs .deb / .rpm / source-archive .asc starting
    # in v0.7.5. Auto-fetchable by fingerprint from public keyservers, so
    # makepkg verifies cleanly on first install without manual gpg --recv-keys.
    '9CCF7915B750CAE8B095ED1AA3FC9F33FD209279'
)
# pkgver uses the dot form for a release candidate (1.2.1.rc1) because pacman
# forbids hyphens there; _vt_ver is the upstream tag form (1.2.1-rc1) used in
# URLs, asset names and the source archive's top directory.
_vt_ver="${pkgver/.rc/-rc}"
_github="https://github.com/peteonrails/voxtype/releases/download/v$_vt_ver"

# Architecture-independent files: config, service unit, shell completions,
# license, docs, desktop entry + launcher, and the signed source archive
# (Quickshell QML tree, Omarchy Settings plugin, OSD style/recipe examples,
# identical on every arch).
source=(
    "config-$pkgver.toml::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/config/default.toml"
    "voxtype-$pkgver.service::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/systemd/voxtype.service"
    "voxtype-$pkgver.bash::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/completions/voxtype.bash"
    "voxtype-$pkgver.zsh::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/completions/voxtype.zsh"
    "voxtype-$pkgver.fish::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/completions/voxtype.fish"
    "LICENSE-$pkgver::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/LICENSE"
    "README-$pkgver.md::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/README.md"
    # Desktop entry + terminal launcher for `voxtype configure` (TUI surfaced in walker/rofi/etc.)
    "voxtype-configure-$pkgver.desktop::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/voxtype-configure.desktop"
    "voxtype-configure-launcher-$pkgver::https://raw.githubusercontent.com/peteonrails/voxtype/v$_vt_ver/packaging/scripts/voxtype-configure-launcher"
    # Quickshell QML tree and the Omarchy Settings plugin, copied from the
    # signed source archive. Hand-listing individual QML files here is how
    # #488, #697, and #762 happened: scripts/package.sh tars the whole
    # quickshell/ directory, so deb and rpm never drifted, while this
    # PKGBUILD's enumeration silently fell behind three times. The
    # auto-generated GitHub archive is signed byte-for-byte by CI (see the
    # #415 post-mortem), so we verify it like every binary.
    "voxtype-$pkgver.tar.gz::https://github.com/peteonrails/voxtype/archive/refs/tags/v$_vt_ver.tar.gz"
    "voxtype-$pkgver.tar.gz.asc::$_github/voxtype-$_vt_ver.tar.gz.asc"
)
sha256sums=(
    '6892f308ad2d79476c32bfa9e4365fcbd29f6211932e7bb215c56a331b10d73c'  # config/default.toml
    '6cd17bf6ee7b715005c3bb01f2304e98fa0e006d6c2c0be7fe2a88a5f302119a'  # voxtype.service
    '3cb6e657de4b3fbad4df61e031a44bd757bfe2da15d7b9946116549adf3f76c2'  # voxtype.bash
    'e37d12dc953d66c435502119f71150f5d1618274ccf4475d8a78a2cf05cdcd95'  # voxtype.zsh
    '8018df5031cda5a8c24b06b683e049b7293d7ac008a9e7e3656c39ba14f836d5'  # voxtype.fish
    '31123c45b4ff9cb5fd9e01083350fea6ccaf14969013fd48e4c95fdf89e6eb4b'  # LICENSE
    'b3aeb99361262fd9735ad0d190a2f70fd5c2cc1e5794707377b063dad6ad6b6d'  # README.md
    '93c6ae3e47f95486d1e4fa2572d1e367e83f813706eaf190ec676709bcc89e17'  # voxtype-configure.desktop
    'ce367b2c0b9c830945aaf59cb321352a9b24be77022b67696ac5f9198ebae213'  # voxtype-configure-launcher
    '0165fa3b942ad30c74491d660118677e69c2bc87943d320007ae5688e87d221f'  # voxtype-$pkgver.tar.gz (source archive)
    'SKIP'  # voxtype-$pkgver.tar.gz.asc
)

# Every release asset per arch, as variant|asset|sha256. The download is
# voxtype-$_vt_ver-linux-<arch>-<asset> plus its detached .asc signature,
# saved as voxtype-$pkgver-<asset>. Variant "common" is always installed.
# Checksums come from the release's CI-signed SHA256SUMS.txt via
# scripts/aur-fill-sums.sh; the three GPU ONNX workers are the same build,
# so their sums match.
_vt_assets_x86_64=(
    # Whisper binaries, each followed by its GGUF worker (new in 1.2.0).
    # baseline: x86-64-v2, for pre-AVX2 CPUs (#612). Its worker is the
    # generic voxtype-gguf-worker every binary falls back to.
    'baseline|baseline|751881207f646df69d8b31fde60fa65d577bc56625fb26c455d2c6e0fb598ad0'
    'baseline|baseline.gguf-worker|a188aa454b90e3e013aa2b2a5cbd6abd86dc25a32fe9c1cd587ea5f46b32932f'
    'avx2|avx2|55083ac28630400ecf3840adcc7d8fdcac0fc2059a7e3897d85d5b87a015fff3'
    'avx2|avx2.gguf-worker|7e774e5dfabef3d8b423c3a7735f41600f72bc0bdf4de8b44ff3805ed366f5d9'
    'avx512|avx512|ddbdeb69f609487e959ab820a7bd818f80b1764ffcb2e94fdb32178afb47c634'
    'avx512|avx512.gguf-worker|576980b31f215b95338cca1e20ea2a9a84638471ad5a408cc01d475319c99e10'
    'vulkan|vulkan|3a8011676e23281cbb82080631892b60d05813ea975dbb1909b6c12bbb4ca7e6'
    'vulkan|vulkan.gguf-worker|4ba40ef872ed91c5afc45edcc4bd3840a0bcd6cb8d14de85befc65edfe3ff435'
    # ONNX CPU binaries (Parakeet, Moonshine, SenseVoice, Paraformer, Dolphin,
    # Omnilingual, Cohere) plus their Vulkan-capable GGUF workers
    'onnx-avx2|onnx-avx2|d8523c16ae9efa42b5a0a260aaf79081bd71bd3b4f59cf1895344082acbd3624'
    'onnx-avx2|onnx-avx2.gguf-worker|443e0217c40591d877a23552300b9204407410455af8f93ee2eff4609b22c656'
    'onnx-avx512|onnx-avx512|aefa706053d97ca0105c0a070177b1d930c4e6de49d93a13ba71de350ce3b691'
    'onnx-avx512|onnx-avx512.gguf-worker|035a4efca09ad2245ff0c3cbae0895a043c8b790a30c22ce119f877bc8c03201'
    # ONNX CUDA 12 (CUDA 12.x hosts: Ubuntu LTS, Debian, older Fedora)
    'onnx-cuda-12|onnx-cuda-12|95ef157eebfb14f1a8d15b360ec15c2691f16a34ace81316916d8ee80b149d04'
    'onnx-cuda-12|onnx-cuda-12.gguf-worker|8a8eec05093a796828711e652ceb446fb33f4c59f03895599e3b1d18eaf08c22'
    'onnx-cuda-12|onnx-cuda-12.libonnxruntime_providers_cuda.so|a8584727d51ba646ac63fc991c2f36ad6cd5b8cc8b1141896e46938700b888d0'
    'onnx-cuda-12|onnx-cuda-12.libonnxruntime_providers_shared.so|1b028afc079628d76a28d7eb09700a4baead4a27f9634ba82c35398486134114'
    # ONNX CUDA 13 (CUDA 13.x hosts: Arch, rolling distros, driver 580+).
    # v0.7.3+: cu13 dlopens ORT at runtime (ort/load-dynamic) because
    # Microsoft's prebuilt is the only ORT 1.24.4 build with Blackwell sm_120
    # coverage and is distributed as .so only.
    'onnx-cuda-13|onnx-cuda-13|f4aafd94dcf3621bcd19fda18f66fbeb204dcdf74f99a2d687a8dab1852d9b9b'
    'onnx-cuda-13|onnx-cuda-13.gguf-worker|f2d5fe569a398a8aab499747d288638ea4752f60cc050d34d6cd7e02d914a3cf'
    'onnx-cuda-13|onnx-cuda-13.libonnxruntime_providers_cuda.so|b6cb7744d0efd2faced5c83ead374c13e7f2630b5a249ffaf393cdb1e092c92b'
    'onnx-cuda-13|onnx-cuda-13.libonnxruntime_providers_shared.so|c6a12593396095f5670160e284c35d1700b7708cf3037b7042e2a5200ccae772'
    'onnx-cuda-13|onnx-cuda-13.libonnxruntime.so.1.24.4|1aacefdf0b4afa145d410b2381bbc3db3d978c485fb182c42a2b0b09f91f5310'
    # ONNX MIGraphX (AMD GPU EP, replaces ROCm in v0.7.0)
    'onnx-migraphx|onnx-migraphx|f406bb1c8606c3702bb58e6d5a855ff2d0694dcb4bf442fafee095987afd4c81'
    'onnx-migraphx|onnx-migraphx.gguf-worker|f2d5fe569a398a8aab499747d288638ea4752f60cc050d34d6cd7e02d914a3cf'
    'onnx-migraphx|onnx-migraphx.libonnxruntime_providers_migraphx.so|33df00b61ef454ab869c8f11829dcda8f0cba2ed5267b9cb882fa87058135552'
    'onnx-migraphx|onnx-migraphx.libonnxruntime_providers_shared.so|dab9c63cb80c4b89cbfd5d3736be309ee2780587bf58cbb391b1b2ffb0f7f466'
    # OSD launcher, GTK4 and Quickshell frontends, audio-bridge sidecar
    'common|osd|8c04da3d69dc3a06226524990b0f49f9b3b290b636572b0732e67f4bcb25743b'
    'common|osd-gtk4|fdcffc82c12a9a936d89c0cb9eedca69e1c4771896d1f8ac8aa80ea8fbf918f1'
    'common|osd-quickshell|6658a02fc72c6b46f77131095c35f9d1a87dabf99fa2ec734dc17f3330e429e4'
    'common|audio-bridge|41cd465ee663c802497e8e6af5f8bf1d5831ac435464a3e85e26387e0781288b'
    # Meeting window for desktops without Quickshell (new in 1.3.0)
    'common|meetings-gtk4|5eaf84da7c108eb3cabcd6e02b43f78ee98405f2c9b037364145bf224ad57c86'
)
_vt_assets_aarch64=(
    # aarch64: one generic CPU Whisper binary and one generic ONNX binary. No
    # AVX2/AVX-512 split exists on this architecture, and no GPU variant ships
    # yet (#547). Experimental until validated on real Pi/Ampere/Graviton/
    # Snapdragon X hardware (see .github/workflows/build-linux.yml).
    'cpu|cpu|e75b221b9763bcfcf2a5111dc751b3aa276df662f2d7eca2da54addb209e83a4'
    'cpu|cpu.gguf-worker|77f67faff45d819f1b2b6814ccad868a8bde2d62ee5219cdce32df0cb72fcc12'
    'onnx|onnx|8eadcb8eb7c27bb1f08fa350fa99bd18bf33b148b55028a08d6c702de2177d9f'
    'onnx|onnx.gguf-worker|b2efaddae8927d469c3262ef7b04a852efde0cab79192d793d3045379e9feb2c'
    'common|osd|90e6270e2b71b7398760fd046d64e1c510c725e594ca988d2de9b21c6a4beb57'
    'common|osd-gtk4|08c0528126711ab06b864973c8f73274e995a5d5b97d44f7cd7de661aca9120d'
    'common|osd-quickshell|d4edd4a1f77ccfeed6b55dcd960833376a2b2aaec5227c336de27f8e399bbd0f'
    'common|audio-bridge|7e8b175e32e16a35b7dfece9630fe118e0d99651a3778e1dc0b80fe832561381'
    'common|meetings-gtk4|06a91c4d8eb2200397c0b4ea5f2c01717be740286292e9d71be96c1b455c64d9'
)

# Every variant per arch, in the order package-variants lists them.
_vt_variants_x86_64=(baseline avx2 avx512 vulkan onnx-avx2 onnx-avx512 onnx-cuda-12 onnx-cuda-13 onnx-migraphx)
_vt_variants_aarch64=(cpu onnx)

# Every path the selector reads goes through _vt_root, empty on a real build,
# so scripts/test-aur-bin.sh can point it at a fixture tree.
: "${_vt_root:=}"

_vt_die() {
    printf '==> ERROR: %s\n' "$*" >&2
    exit 1
}

# Echo the variants valid for arch $1.
_vt_known() {
    local -n _known="_vt_variants_$1"
    printf '%s\n' "${_known[*]}"
}

# The host's CUDA runtime major (12 or 13), matching voxtype-bin.install's
# _detect_cuda_major. Defaults to 13 like the install script's upgrade path.
_vt_cuda_major() {
    local major
    if [[ -z $_vt_root ]] && command -v ldconfig >/dev/null 2>&1; then
        for major in 13 12; do
            if ldconfig -p 2>/dev/null | grep -q "libcudart\.so\.$major\b"; then
                echo "$major"
                return 0
            fi
        done
    fi
    for major in 13 12; do
        if [[ -e $_vt_root/usr/lib/libcudart.so.$major || -e $_vt_root/opt/cuda/lib64/libcudart.so.$major ]]; then
            echo "$major"
            return 0
        fi
    done
    echo 13
}

# Follow a symlink chain inside $_vt_root and echo the final path (without
# the root prefix). Stops after 8 hops or at a dangling link.
_vt_follow() {
    local path=$1 hops=0 next
    while [[ -L $_vt_root$path ]] && (( hops < 8 )); do
        next=$(readlink -- "$_vt_root$path") || break
        if [[ $next == /* ]]; then
            path=$next
        else
            path="${path%/*}/$next"
        fi
        hops=$((hops + 1))
    done
    printf '%s\n' "$path"
}

# Echo the binary /usr/bin/voxtype dispatches to: a symlink's target, or the
# exec line of the wrapper voxtype-bin.install writes for GPU ONNX variants.
_vt_active_binary() {
    local bin=/usr/bin/voxtype target=""
    if [[ -L $_vt_root$bin ]]; then
        target=$(_vt_follow "$bin")
    elif [[ -f $_vt_root$bin ]]; then
        target=$(sed -n 's/^exec \([^ ]*\).*/\1/p' "$_vt_root$bin" 2>/dev/null | head -n 1)
        if [[ -n $target ]]; then
            target=$(_vt_follow "$target")
        fi
    fi
    printf '%s\n' "$target"
}

# Map a requested name or an installed binary name to a variant, or echo
# nothing. Accepts an optional "voxtype-" prefix and the names older releases
# installed: voxtype-parakeet-* (0.6.x), voxtype-onnx-rocm and the
# unversioned voxtype-onnx-cuda (before 0.7.0).
_vt_normalize() {
    local name=${1#voxtype-}
    case "$name" in
        parakeet-avx2) name=onnx-avx2 ;;
        parakeet-avx512) name=onnx-avx512 ;;
        onnx-rocm|migraphx) name=onnx-migraphx ;;
        onnx-cuda|cuda) name="onnx-cuda-$(_vt_cuda_major)" ;;
        cuda-12|cuda-13) name="onnx-$name" ;;
    esac
    printf '%s\n' "$name"
}

# Echo the variant the installed /usr/bin/voxtype runs, if it is one of ours.
_vt_active_variant() {
    local tarch=$1 target variant
    target=$(_vt_active_binary)
    case "$target" in
        /usr/lib/voxtype/*) ;;
        *) return 0 ;;
    esac
    variant=$(_vt_normalize "${target##*/}")
    if [[ " $(_vt_known "$tarch") " == *" $variant "* ]]; then
        printf '%s\n' "$variant"
    fi
}

_vt_cpu_tier() {
    local cpuinfo=$_vt_root/proc/cpuinfo
    if grep -qw avx512f "$cpuinfo" 2>/dev/null; then
        echo avx512
    elif grep -qw avx2 "$cpuinfo" 2>/dev/null; then
        echo avx2
    else
        echo baseline
    fi
}

# Choose the variants for arch $1 and set _vt_selected and _vt_explicit (both
# in _vt_variants_<arch> order). _vt_explicit is what package-variants
# records as asked for, so the next build keeps it.
_vt_select() {
    local tarch=$1 want=" " explicit=" " name variant all=0 drop_recorded=0 known
    known=" $(_vt_known "$tarch") "

    local request=${VOXTYPE_VARIANTS:-}
    request=${request//,/ }
    for name in $request; do
        case "$name" in
            all) all=1 ;;
            default) drop_recorded=1 ;;
            *)
                variant=$(_vt_normalize "$name")
                if [[ $known != *" $variant "* ]]; then
                    _vt_die "VOXTYPE_VARIANTS: unknown variant '$name' for $tarch. Valid:$known(or all, default)"
                fi
                explicit+="$variant "
                ;;
        esac
    done

    if (( ${PRINTSRCINFO:-0} )); then
        # .SRCINFO lists every source and checksum regardless of the machine
        # that generates it; makepkg sets PRINTSRCINFO for --printsrcinfo.
        all=1
    fi

    if (( all )); then
        explicit=$known
    elif (( ! drop_recorded )); then
        local record=$_vt_root/usr/lib/voxtype/package-variants recorded=""
        if [[ -f $record ]]; then
            recorded=$(sed -n 's/^explicit=//p' "$record" 2>/dev/null | head -n 1)
        fi
        for name in $recorded; do
            variant=$(_vt_normalize "$name")
            # A recorded name this release no longer ships is dropped quietly.
            if [[ $known == *" $variant "* ]]; then
                explicit+="$variant "
            fi
        done
    fi

    want+="$explicit "
    if [[ $tarch == aarch64 ]]; then
        want+="cpu "
    else
        want+="$(_vt_cpu_tier) baseline vulkan "
    fi
    want+="$(_vt_active_variant "$tarch") "

    _vt_selected=()
    _vt_explicit=()
    for variant in $(_vt_known "$tarch"); do
        if [[ $want == *" $variant "* ]]; then
            _vt_selected+=("$variant")
        fi
        if [[ $explicit == *" $variant "* ]]; then
            _vt_explicit+=("$variant")
        fi
    done
}

# Fill source_<arch>/sha256sums_<arch> from _vt_assets_<arch> for the
# variants in the remaining arguments. Each asset is followed by its .asc
# signature.
_vt_add_sources() {
    local tarch=$1 entry e_variant e_asset e_sum
    shift
    local -n _src="source_$tarch" _sums="sha256sums_$tarch" _table="_vt_assets_$tarch"
    _src=()
    _sums=()
    for entry in "${_table[@]}"; do
        IFS='|' read -r e_variant e_asset e_sum <<<"$entry"
        if [[ $e_variant != common && " $* " != *" $e_variant "* ]]; then
            continue
        fi
        _src+=("voxtype-$pkgver-$e_asset::$_github/voxtype-$_vt_ver-linux-$tarch-$e_asset"
               "voxtype-$pkgver-$e_asset.asc::$_github/voxtype-$_vt_ver-linux-$tarch-$e_asset.asc")
        _sums+=("$e_sum" 'SKIP')
    done
}

_vt_carch=${CARCH:-$(uname -m)}
for _vt_arch in "${arch[@]}"; do
    if [[ $_vt_arch == "$_vt_carch" ]]; then
        _vt_select "$_vt_arch"
        _vt_add_sources "$_vt_arch" "${_vt_selected[@]}"
    else
        # Never downloaded on this machine; list everything so the arrays
        # stay complete for any tool that reads them.
        # shellcheck disable=SC2046 # one argument per variant
        _vt_add_sources "$_vt_arch" $(_vt_known "$_vt_arch")
    fi
done
unset _vt_arch

if (( ! ${PRINTSRCINFO:-0} && ! ${INFAKEROOT:-0} )); then
    printf '  -> %s\n' "voxtype-bin variants: ${_vt_selected[*]} (set VOXTYPE_VARIANTS to add more; see the PKGBUILD header)" >&2
fi

# Install one variant's binary, GGUF worker and companion libraries.
#
# voxtype looks beside its resolved executable (/proc/self/exe) for
# voxtype-gguf-worker-<variant>, then for the generic voxtype-gguf-worker.
# The baseline (x86-64-v2) worker is the generic one on x86_64, so every CPU
# can start it; on aarch64 the cpu worker is. avx2/avx512 get CPU workers;
# vulkan and every ONNX variant get Vulkan-capable workers, which fall back to
# the CPU when no Vulkan device initializes.
#
# GPU ONNX binaries each live in their own subdirectory next to the EP
# companion shared libs they dlopen at runtime. ort 2.0.0-rc.12's CUDA and
# MIGraphX EPs resolve their .so files via /proc/self/exe; if they aren't
# co-located, EP registration fails and ort silently falls back to CPU.
# /proc/self/exe follows symlinks, so the names /usr/lib/voxtype/voxtype-onnx-*
# are symlinks into these subdirs. Each subdir also holds that variant's GGUF
# worker and a symlink to the generic worker.
_vt_install_variant() {
    local v=$1 lib="$pkgdir/usr/lib/voxtype" src="$srcdir/voxtype-$pkgver"
    case "$v" in
        baseline|cpu)
            install -Dm755 "$src-$v" "$lib/voxtype-$v"
            install -Dm755 "$src-$v.gguf-worker" "$lib/voxtype-gguf-worker"
            ;;
        avx2|avx512|vulkan|onnx-avx2|onnx-avx512|onnx)
            install -Dm755 "$src-$v" "$lib/voxtype-$v"
            install -Dm755 "$src-$v.gguf-worker" "$lib/voxtype-gguf-worker-$v"
            ;;
        onnx-cuda-12|onnx-cuda-13|onnx-migraphx)
            local sub=${v#onnx-} so
            install -Dm755 "$src-$v" "$lib/$sub/voxtype-$v"
            install -Dm755 "$src-$v.gguf-worker" "$lib/$sub/voxtype-gguf-worker-$v"
            ln -sf ../voxtype-gguf-worker "$lib/$sub/voxtype-gguf-worker"
            ln -sf "$sub/voxtype-$v" "$lib/voxtype-$v"
            case "$v" in
                onnx-cuda-12|onnx-cuda-13) so="libonnxruntime_providers_cuda.so" ;;
                onnx-migraphx) so="libonnxruntime_providers_migraphx.so" ;;
            esac
            install -Dm644 "$src-$v.$so" "$lib/$sub/$so"
            install -Dm644 "$src-$v.libonnxruntime_providers_shared.so" \
                "$lib/$sub/libonnxruntime_providers_shared.so"
            if [[ $v == onnx-cuda-13 ]]; then
                # cu13 dlopens ORT (ort/load-dynamic): ship Microsoft's
                # libonnxruntime under its SONAME plus the libonnxruntime.so
                # name ort resolves relative to /proc/self/exe.
                install -Dm644 "$src-$v.libonnxruntime.so.1.24.4" \
                    "$lib/$sub/libonnxruntime.so.1.24.4"
                ln -sf libonnxruntime.so.1.24.4 "$lib/$sub/libonnxruntime.so"
            fi
            if [[ $v == onnx-migraphx ]]; then
                # Compatibility name for scripts written before the AMD EP
                # moved from ROCm to MIGraphX in v0.7.0.
                ln -sf voxtype-onnx-migraphx "$lib/voxtype-onnx-rocm"
            fi
            ;;
        *)
            printf '==> ERROR: voxtype-bin: no install rule for variant %s\n' "$v" >&2
            return 1
            ;;
    esac
}

package() {
    local _v
    for _v in "${_vt_selected[@]}"; do
        _vt_install_variant "$_v"
    done

    # /usr/bin/voxtype and the unversioned voxtype-onnx-cuda symlink are
    # created by the .install script's post_install/post_upgrade hooks so
    # they can pick the right CPU tier and CUDA variant for the host.

    # Which variants this build holds, for `voxtype setup` hints and for the
    # next build to keep the ones asked for (contract 2.3 in the 1.2.1 plan).
    {
        printf '# voxtype-bin %s-%s: variants selected when the package was built\n' "$pkgver" "$pkgrel"
        printf 'install_method=aur-bin\n'
        printf 'included=%s\n' "${_vt_selected[*]}"
        printf 'explicit=%s\n' "${_vt_explicit[*]}"
    } > "$pkgdir/usr/lib/voxtype/package-variants"
    chmod 644 "$pkgdir/usr/lib/voxtype/package-variants"

    # OSD launcher + GTK4 frontend. The launcher resolves /proc/self/exe and
    # probes its parent directory, so it finds /usr/lib/voxtype/voxtype-osd-gtk4
    # and voxtype-osd-quickshell without needing them on PATH. Only the
    # launcher gets a /usr/bin symlink.
    install -Dm755 "$srcdir/voxtype-$pkgver-osd" "$pkgdir/usr/lib/voxtype/voxtype-osd"
    install -Dm755 "$srcdir/voxtype-$pkgver-osd-gtk4" "$pkgdir/usr/lib/voxtype/voxtype-osd-gtk4"
    install -Dm755 "$srcdir/voxtype-$pkgver-osd-quickshell" "$pkgdir/usr/lib/voxtype/voxtype-osd-quickshell"
    install -d "$pkgdir/usr/bin"
    ln -sf /usr/lib/voxtype/voxtype-osd "$pkgdir/usr/bin/voxtype-osd"

    # Meeting window for desktops without Quickshell. `voxtype meeting view`
    # finds it beside the running binary and only uses it when libgtk-4
    # loads. Mirrors scripts/package.sh.
    install -Dm755 "$srcdir/voxtype-$pkgver-meetings-gtk4" "$pkgdir/usr/lib/voxtype/voxtype-meetings-gtk4"

    # voxtype-audio-bridge: NDJSON sidecar that streams audio levels over a
    # UNIX socket to the Quickshell OSD. Lives in /usr/bin because the
    # quickshell launcher exec's it directly by basename.
    install -Dm755 "$srcdir/voxtype-$pkgver-audio-bridge" "$pkgdir/usr/bin/voxtype-audio-bridge"

    # Quickshell QML tree. The frontend looks for shell.qml under
    # /usr/share/voxtype/quickshell/ after user/runtime paths. The
    # voxtype-shared/ subdirectory holds a QML module (Theme, StateReader,
    # AudioBridge) registered via qmldir; keep the layout intact or
    # `import voxtype-shared 1.0` fails to resolve.
    # Copy the whole tree so a QML file added upstream can never be missed
    # here (the #697/#762 failure class). Mirrors scripts/package.sh exactly.
    install -d "$pkgdir/usr/share/voxtype"
    cp -a "$srcdir/voxtype-$_vt_ver/quickshell" "$pkgdir/usr/share/voxtype/"
    find "$pkgdir/usr/share/voxtype/quickshell" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/quickshell" -type d -exec chmod 755 {} +

    # Omarchy Settings plugin, in the versioned layout every package shares:
    # io.voxtype.settings/<version>/Panel.qml, so each upgrade gives Omarchy
    # a new entry URL. Staged by the same script as deb and rpm. Users link it
    # with `voxtype setup omarchy`, or the daemon links it on first start;
    # this hook runs as root and never touches a home directory.
    bash "$srcdir/voxtype-$_vt_ver/scripts/stage-omarchy-plugin.sh" \
        "$srcdir/voxtype-$_vt_ver/omarchy-plugin" \
        "$pkgdir/usr/share/voxtype/omarchy-plugin"
    local _plugin="$pkgdir/usr/share/voxtype/omarchy-plugin/io.voxtype.settings"
    if [[ ! -f $_plugin/$_vt_ver/Panel.qml ]] ||
        ! grep -q "\"version\"[[:space:]]*:[[:space:]]*\"$_vt_ver\"" "$_plugin/manifest.json"; then
        printf '==> ERROR: voxtype-bin: the Omarchy plugin manifest does not match version %s\n' \
            "$_vt_ver" >&2
        return 1
    fi

    # OSD style packages and recipes. The style resolver searches
    # /usr/share/voxtype/osd/<name> after the user paths, so shipping the
    # example packages gives [osd] style = "<name>" something to resolve out
    # of the box; a user copy in ~/.config or ~/.local/share still shadows
    # them. Whole trees from the same source tarball, no extra sources.
    install -d "$pkgdir/usr/share/voxtype/osd" "$pkgdir/usr/share/voxtype/osd-recipes"
    cp -a "$srcdir/voxtype-$_vt_ver/examples/osd-packages/." "$pkgdir/usr/share/voxtype/osd/"
    find "$pkgdir/usr/share/voxtype/osd" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/osd" -type d -exec chmod 755 {} +
    cp -a "$srcdir/voxtype-$_vt_ver/examples/osd-recipes/." "$pkgdir/usr/share/voxtype/osd-recipes/"
    find "$pkgdir/usr/share/voxtype/osd-recipes" -type f -exec chmod 644 {} +
    find "$pkgdir/usr/share/voxtype/osd-recipes" -type d -exec chmod 755 {} +

    # Desktop entry for the TUI configure command, surfaced in walker/rofi/fuzzel/etc.
    # The launcher discovers a terminal emulator and runs `voxtype configure` inside it.
    install -Dm755 "$srcdir/voxtype-configure-launcher-$pkgver" \
        "$pkgdir/usr/bin/voxtype-configure-launcher"
    install -Dm644 "$srcdir/voxtype-configure-$pkgver.desktop" \
        "$pkgdir/usr/share/applications/voxtype-configure.desktop"

    # Voxtype Meetings launcher entry, and voxtype's own icon (named by both
    # desktop entries' Icon=voxtype and by notifications), from the signed
    # source archive. Mirrors scripts/package.sh.
    install -Dm644 "$srcdir/voxtype-$_vt_ver/packaging/voxtype-meetings.desktop" \
        "$pkgdir/usr/share/applications/voxtype-meetings.desktop"
    install -Dm644 "$srcdir/voxtype-$_vt_ver/assets/icon.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/voxtype.svg"
    install -Dm644 "$srcdir/voxtype-$_vt_ver/assets/icon.png" \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/voxtype.png"

    # Install default configuration
    install -Dm644 "$srcdir/config-$pkgver.toml" "$pkgdir/etc/voxtype/config.toml"

    # Install systemd user service
    install -Dm644 "$srcdir/voxtype-$pkgver.service" "$pkgdir/usr/lib/systemd/user/voxtype.service"

    # Install documentation. THIRD_PARTY.md (from the signed source archive)
    # carries the attribution for bundled models and data, as the deb does.
    install -Dm644 "$srcdir/README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$srcdir/voxtype-$_vt_ver/THIRD_PARTY.md" \
        "$pkgdir/usr/share/doc/$pkgname/THIRD_PARTY.md"

    # Install license
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Install shell completions
    install -Dm644 "$srcdir/voxtype-$pkgver.bash" "$pkgdir/usr/share/bash-completion/completions/voxtype"
    install -Dm644 "$srcdir/voxtype-$pkgver.zsh" "$pkgdir/usr/share/zsh/site-functions/_voxtype"
    install -Dm644 "$srcdir/voxtype-$pkgver.fish" "$pkgdir/usr/share/fish/vendor_completions.d/voxtype.fish"
}
