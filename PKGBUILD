# Maintainer: Wisbendji Fimerlus <archledger236@gmail.com>
# Generated from packaging/arch/PKGBUILD by scripts/arch-git-pkgbuild.py:
# edit that recipe, then run the script (CI checks this file is current).
# The nightly channel (docs/architecture/adr/0037-nightly-channel.md): builds main.
pkgbase=irlume-git
pkgname=(irlume-git irlume-kcm-git)
pkgver=0.22.0
pkgrel=1
pkgdesc="Face authentication for Linux: IR cameras, consent-gated, photo-spoofing resistant, TPM-sealed, password always works (nightly: builds main)"
arch=('x86_64')
url="https://irlume.org/"
license=('GPL-3.0-or-later')
# Arch ships onnxruntime 1.24+ but SPLIT into onnxruntime-cpu / -cuda / -rocm,
# each Provides=onnxruntime. Depend on the virtual 'onnxruntime' so any variant
# the user has satisfies it (no conflict); a fresh install prompts to pick one,
# choose onnxruntime-cpu.
depends=('onnxruntime' 'tpm2-tss' 'pam' 'polkit' 'dbus')
# clang: v4l2-sys-mit generates its V4L2 bindings with bindgen, which needs
# libclang at build time; without it makepkg fails on a clean system.
makedepends=('git' 'rust' 'cargo' 'gcc' 'clang' 'cmake' 'extra-cmake-modules' 'qt6-base' 'qt6-declarative' 'kcmutils' 'kcoreaddons' 'kio')
# Only the nightly recipe builds the capable base. Its receipt hashes the
# installed daemon, so package() strips the daemon before hashing and makepkg
# must not strip it again.
if [[ ${IRLUME_LITERT_CAPABLE:-} == 1 ]]; then
    if [[ ${pkgname[0]} != irlume-git ]]; then
        printf '==> ERROR: LiteRT is unavailable in the v%s release recipe; use packaging/arch-git/PKGBUILD (irlume-git)\n' "$pkgver" >&2
        return 1
    fi
    options=('!strip' '!debug')
fi
# The code comes from main over HTTPS. It is not signature-checked: commits
# on main are GitHub's squash merges, signed by GitHub's web-flow key, not
# by the release key the release recipe checks tags with (ADR-0037).
# The ONNX model weights are NOT in the
# tag; they are hosted as release assets on the version-independent `models-v2`
# release (kept out of Git LFS so builds do not consume the account's LFS
# bandwidth quota). makepkg downloads and checksum-verifies them as extra
# sources here, and prepare() stages them into the build tree.
source=("irlume::git+https://github.com/archledger/irlume.git#branch=main"
        "glintr100.onnx::https://github.com/archledger/irlume/releases/download/models-v2/glintr100.onnx"
        "face_detection_yunet_2023mar.onnx::https://github.com/archledger/irlume/releases/download/models-v2/face_detection_yunet_2023mar.onnx"
        "face_landmark.onnx::https://github.com/archledger/irlume/releases/download/models-v2/face_landmark.onnx"
        "blaze_face_short_range.onnx::https://github.com/archledger/irlume/releases/download/models-v2/blaze_face_short_range.onnx"
        "face_landmarks_detector.tflite::https://github.com/archledger/irlume/releases/download/models-v2/face_landmarks_detector.tflite"
        "liveness_vit.onnx::https://github.com/archledger/irlume/releases/download/models-v2/liveness_vit.onnx"
        "flir.onnx::https://github.com/archledger/irlume/releases/download/models-v2/flir.onnx"
        # TFLite C runtime (#295): no current Arch/AUR system package exists
        # (AUR libtensorflow-lite is 2.4-era), so the pinned irlume-built
        # artifact bundles at the daemon resolver's first probed path.
        "libtensorflowlite_c-v2.19.0-linux-x64.tar.gz::https://github.com/archledger/irlume/releases/download/tflite-runtime-v2.19.0/libtensorflowlite_c-v2.19.0-linux-x64.tar.gz")
sha256sums=('SKIP'
            'a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60'
            '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4'
            '821683be088447839638f79d64268bd501bdb72e5d9e262ec981c7e252956caf'
            'c5453678015f6289c1d77bda88a8ba9c87574f01de1a05ba1909b9a7e08b237b'
            'c7d54204ce0448474c7f3fa9af494787c0965cbdd6f20fc72867e43046bd43d5'
            'bd97ec01fc990f22b825f51005c883a5f073cdd6c78bcd2a688b3493cf261cbd'
            'df80cea7228b92562692e56aac965d35766c77399159798c552fb3c77b410c72'
            'dd3abcdbc0f35a9466a682358955ac3826a9a81590cd6b8abcf98548e17bd311')

# The last release tag, the commits since it and the commit, as the Arch VCS
# package guidelines spell it: v0.15.0-139-g3c162b83 -> 0.15.0.r139.g3c162b83,
# which vercmp puts after 0.15.0 and before 0.15.1 (ADR-0037 section 2).
pkgver() {
    cd "$srcdir/irlume"
    git describe --long --tags --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "$srcdir/irlume"
    # Stage the release-hosted weights (makepkg already downloaded and verified
    # them from the sources above) into the tree the build expects.
    mkdir -p models
    cp "$srcdir"/glintr100.onnx "$srcdir"/face_detection_yunet_2023mar.onnx \
       "$srcdir"/face_landmark.onnx "$srcdir"/blaze_face_short_range.onnx \
       "$srcdir"/face_landmarks_detector.tflite "$srcdir"/liveness_vit.onnx \
       "$srcdir"/flir.onnx models/
}

build() {
    cd "$srcdir/irlume"
    # rustc stores each source file's path for panic locations, in .rodata
    # with or without debug information (#1524). By default the cargo
    # registry, cargo's git checkouts and a rustup toolchain's standard-library
    # sources lie under $HOME; the checkout is $srcdir/irlume. Both are mapped
    # to fixed names. Cargo reads its flags from the first of these that is
    # set: CARGO_ENCODED_RUSTFLAGS, RUSTFLAGS, the target.*.rustflags entries,
    # then build.rustflags, whose environment form is CARGO_BUILD_RUSTFLAGS.
    # The flags of the first, second or last kind that are set are kept, the
    # two mappings are added, and the whole is passed in
    # CARGO_ENCODED_RUSTFLAGS. RUSTFLAGS cannot carry a path with a space in
    # it, since cargo splits it at whitespace; the unit separator can. A
    # config.toml entry or a CARGO_TARGET_*_RUSTFLAGS variable is not read.
    # Of several matching mappings rustc applies the last, so the checkout's
    # follows the home directory's.
    local unit=$'\x1f' # separates the flags of CARGO_ENCODED_RUSTFLAGS
    local -a flags
    if [[ -v CARGO_ENCODED_RUSTFLAGS ]]; then
        IFS="$unit" read -r -d '' -a flags < <(printf '%s\0' "$CARGO_ENCODED_RUSTFLAGS")
    elif [[ -v RUSTFLAGS ]]; then
        read -r -d '' -a flags < <(printf '%s\0' "$RUSTFLAGS")
    elif [[ -v CARGO_BUILD_RUSTFLAGS ]]; then
        read -r -d '' -a flags < <(printf '%s\0' "$CARGO_BUILD_RUSTFLAGS")
    fi
    flags+=("--remap-path-prefix=$HOME=/build" "--remap-path-prefix=$srcdir/irlume=/build")
    local encoded
    encoded="$(IFS="$unit"; printf '%s' "${flags[*]}")"
    export CARGO_ENCODED_RUSTFLAGS="$encoded"
    local features=()
    if [[ ${IRLUME_LITERT_CAPABLE:-} == 1 ]]; then
        features=(--features irlume-daemon/litert-backend)
    fi
    local cargo_target="x86_64-unknown-linux-gnu"
    if [[ -n "${CARGO_BUILD_TARGET:-}" && "$CARGO_BUILD_TARGET" != "$cargo_target" ]]; then
        printf '==> ERROR: unsupported CARGO_BUILD_TARGET=%s (expected %s)\n' "$CARGO_BUILD_TARGET" "$cargo_target" >&2
        return 1
    fi
    # Bind Cargo's output directory and target triple explicitly so neither an
    # inherited CARGO_TARGET_DIR nor CARGO_BUILD_TARGET / build.target can
    # redirect compilation while package_irlume() collects stale flat binaries.
    CARGO_TARGET_DIR="$srcdir/irlume/target" cargo build --release --locked --target "$cargo_target" "${features[@]}"
    # Plasma System Settings module (split package irlume-kcm).
    cmake -S kcm -B kcm-build
    cmake --build kcm-build
}

# The capable block's guards (IRLUME_LITERT_CAPABLE=1). Each sets the variable
# named by $1 or says why and fails, so a malformed value stops makepkg rather
# than being stamped into the receipt or a provides entry.
_irlume_sha256() {
    local _irlume_digest
    _irlume_digest=$(sha256sum < "$2" | cut -d' ' -f1) || _irlume_digest=
    if [[ ! $_irlume_digest =~ ^[0-9a-f]{64}$ ]]; then
        printf '==> ERROR: the sha256 of %s is not 64 lowercase hexadecimal characters\n' "$2" >&2
        return 1
    fi
    printf -v "$1" %s "$_irlume_digest"
}

# The Cargo application version the daemon is compiled with: its PAYLOAD_ABI is
# "irlume-litert-v1 <CARGO_PKG_VERSION>\n", and every crate takes the root
# [workspace.package] version. Not pkgver, which carries a VCS suffix in -git.
_irlume_app_version() {
    local _irlume_lines
    local _irlume_pattern='^[[:space:]]*version[[:space:]]*=[[:space:]]*"((0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*))"[[:space:]]*$'
    _irlume_lines=$(awk '
        /^\[/ { section = $0; sub(/[[:space:]]*(#.*)?$/, "", section); next }
        section == "[workspace.package]" && /^[[:space:]]*version[[:space:]]*=/
    ' "$2" 2>/dev/null) || _irlume_lines=
    if [[ -z $_irlume_lines || $_irlume_lines == *$'\n'* || ! $_irlume_lines =~ $_irlume_pattern ]]; then
        printf '==> ERROR: %s needs exactly one [workspace.package] version = "MAJOR.MINOR.PATCH"\n' "$2" >&2
        return 1
    fi
    printf -v "$1" %s "${BASH_REMATCH[1]}"
}

package_irlume-git() {
    provides=("irlume=${pkgver}")
    conflicts=('irlume')
    optdepends=('fprintd: fingerprint companion factor')
    backup=('etc/pam.d/irlume-retry-reset')
    # irlume's alone: set globally, the KCM package carried the hooks too, and
    # removing only irlume-kcm ran pre_remove, which stops and disables
    # irlumed while irlume stays installed.
    install=irlume.install
    cd "$srcdir/irlume"
    install -Dm0755 target/x86_64-unknown-linux-gnu/release/irlumed "$pkgdir/usr/bin/irlumed"
    install -Dm0755 target/x86_64-unknown-linux-gnu/release/irlume  "$pkgdir/usr/bin/irlume"
    install -Dm0644 packaging/desktop/io.github.archledger.Irlume.desktop "$pkgdir/usr/share/applications/io.github.archledger.Irlume.desktop"
    install -Dm0644 packaging/desktop/io.github.archledger.Irlume.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.archledger.Irlume.svg"
    install -Dm0644 target/x86_64-unknown-linux-gnu/release/libpam_irlume.so "$pkgdir/usr/lib/security/pam_irlume.so"
    install -Dm0644 target/x86_64-unknown-linux-gnu/release/libpam_irlume_view.so "$pkgdir/usr/lib/security/pam_irlume_view.so"
    # KDE wallet handoff helper. Not in /usr/bin: it is not a command a user
    # runs, it takes a secret on stdin, and it is only meaningful inside a PAM
    # transaction.
    install -Dm0755 target/x86_64-unknown-linux-gnu/release/irlume-kwallet-init "$pkgdir/usr/libexec/irlume/irlume-kwallet-init"
    install -Dm0755 target/x86_64-unknown-linux-gnu/release/irlume-gkr-unlock "$pkgdir/usr/libexec/irlume/irlume-gkr-unlock"
    install -Dm0755 target/x86_64-unknown-linux-gnu/release/irlume-password-verify "$pkgdir/usr/libexec/irlume-password-verify"
    install -Dm0644 packaging/pam/irlume-retry-reset "$pkgdir/etc/pam.d/irlume-retry-reset"
    # One line per model, deliberately not a loop over basenames. The loop that
    # used to be here was keyed on ".onnx", so the mesh model could not join it
    # and was simply forgotten: the unit pointed IRLUME_MESH_MODEL at a file
    # this package never shipped (#360). Being absent is silent, because
    # Engine::with_mesh treats a missing path as a no-op and returns Ok, so the
    # daemon starts but BlazeFace rescue alignment stops working. Spelled out,
    # each model is one line to add and
    # check-packaging-parity.sh can see every name.
    install -Dm0644 models/glintr100.onnx \
        "$pkgdir/usr/share/irlume/models/glintr100.onnx"
    install -Dm0644 models/face_detection_yunet_2023mar.onnx \
        "$pkgdir/usr/share/irlume/models/face_detection_yunet_2023mar.onnx"
    install -Dm0644 models/face_landmark.onnx \
        "$pkgdir/usr/share/irlume/models/face_landmark.onnx"
    install -Dm0644 models/blaze_face_short_range.onnx \
        "$pkgdir/usr/share/irlume/models/blaze_face_short_range.onnx"
    install -Dm0644 models/face_landmarks_detector.tflite \
        "$pkgdir/usr/share/irlume/models/face_landmarks_detector.tflite"
    install -Dm0644 models/liveness_vit.onnx \
        "$pkgdir/usr/share/irlume/models/liveness_vit.onnx"
    install -Dm0644 models/flir.onnx \
        "$pkgdir/usr/share/irlume/models/flir.onnx"
    # Shipped per-camera profiles (ADR-0023): 0755 directory plus any regular
    # cameras.d/*.toml files at 0644 (never README.md).
    install -d -m0755 "$pkgdir/usr/share/irlume/cameras.d"
    local profile
    for profile in cameras.d/*.toml; do
        [[ -e "$profile" || -L "$profile" ]] || continue
        if [[ -L "$profile" || ! -f "$profile" ]]; then
            printf '==> ERROR: non-regular cameras.d profile: %s\n' "$profile" >&2
            return 1
        fi
        install -m0644 "$profile" "$pkgdir/usr/share/irlume/cameras.d/"
    done
    install -Dm0755 "$srcdir/libtensorflowlite_c-v2.19.0-linux-x64/lib/libtensorflowlite_c.so" \
        "$pkgdir/usr/share/irlume/tflite/libtensorflowlite_c.so"
    install -Dm0644 "$srcdir/libtensorflowlite_c-v2.19.0-linux-x64/LICENSE.tensorflow" \
        "$pkgdir/usr/share/irlume/tflite/LICENSE.tensorflow"
    install -Dm0644 "$srcdir/libtensorflowlite_c-v2.19.0-linux-x64/PROVENANCE" \
        "$pkgdir/usr/share/irlume/tflite/PROVENANCE"
    install -Dm0644 "$srcdir/irlume/packaging/licenses/THIRD-PARTY-NOTICES.tflite" \
        "$pkgdir/usr/share/irlume/tflite/THIRD-PARTY-NOTICES"
    install -Dm0644 packaging/polkit/org.irlume.enroll.policy "$pkgdir/usr/share/polkit-1/actions/org.irlume.enroll.policy"
    install -Dm0644 packaging/polkit/org.irlume.recovery-manage.policy "$pkgdir/usr/share/polkit-1/actions/org.irlume.recovery-manage.policy"
    install -Dm0644 packaging/systemd/irlumed.service "$pkgdir/usr/lib/systemd/system/irlumed.service"
    install -Dm0644 packaging/systemd/irlumed.socket "$pkgdir/usr/lib/systemd/system/irlumed.socket"
    # Self-heal: re-applies irlume's greeter PAM lines if a distro update strips
    # them. No-op until `irlume login enable` writes its marker.
    install -Dm0644 packaging/systemd/irlume-reconcile.path "$pkgdir/usr/lib/systemd/system/irlume-reconcile.path"
    install -Dm0644 packaging/systemd/irlume-reconcile.service "$pkgdir/usr/lib/systemd/system/irlume-reconcile.service"
    install -Dm0644 packaging/systemd/irlume-reconcile.timer "$pkgdir/usr/lib/systemd/system/irlume-reconcile.timer"
    install -Dm0644 packaging/systemd/irlume-lightdm-prepare.service "$pkgdir/usr/lib/systemd/system/irlume-lightdm-prepare.service"
    install -Dm0644 packaging/systemd/irlume-lightdm-refresh.service "$pkgdir/usr/lib/systemd/system/irlume-lightdm-refresh.service"
    install -Dm0644 packaging/systemd/irlume-lightdm-refresh.path "$pkgdir/usr/lib/systemd/system/irlume-lightdm-refresh.path"
    install -Dm0644 packaging/systemd/irlume-lightdm-refresh.timer "$pkgdir/usr/lib/systemd/system/irlume-lightdm-refresh.timer"
    install -Dm0644 packaging/lightdm/50-irlume-pam.conf "$pkgdir/usr/lib/systemd/system/lightdm.service.d/50-irlume-pam.conf"
    if [[ ${IRLUME_LITERT_CAPABLE:-} == 1 ]]; then
        # The receipt names the installed files, in Debian's one-line form
        # (packaging/debian/build-deb.sh), so the daemon is stripped first.
        strip --strip-all "$pkgdir/usr/bin/irlumed"
        install -Dm0644 packaging/arch/10-ort.conf "$pkgdir/usr/lib/systemd/system/irlumed.service.d/10-ort.conf"
        local unit="$pkgdir/usr/lib/systemd/system" receipt="$pkgdir/usr/share/irlume/backend-activation-v1.json"
        local daemon_sha service_sha socket_sha drop_in_sha receipt_sha app_version
        _irlume_sha256 daemon_sha "$pkgdir/usr/bin/irlumed" || return 1
        _irlume_sha256 service_sha "$unit/irlumed.service" || return 1
        _irlume_sha256 socket_sha "$unit/irlumed.socket" || return 1
        _irlume_sha256 drop_in_sha "$unit/irlumed.service.d/10-ort.conf" || return 1
        printf '{"version":1,"daemon_sha256":"%s","service_sha256":"%s","socket_sha256":"%s","ort_drop_in_sha256":"%s"}\n' \
            "$daemon_sha" "$service_sha" "$socket_sha" "$drop_in_sha" > "$receipt"
        chmod 0644 "$receipt"
        _irlume_sha256 receipt_sha "$receipt" || return 1
        # The LiteRT payload writes its ABI marker from this provide, read from
        # the tree built here.
        _irlume_app_version app_version "$srcdir/irlume/Cargo.toml" || return 1
        # Appended by index, not with provides+=(...): makepkg --printsrcinfo
        # evaluates every provides+= line in a package function whatever its
        # condition, which would put an empty provides into .SRCINFO.
        provides[${#provides[@]}]="irlume-backend-activation-v1-$receipt_sha"
        provides[${#provides[@]}]="irlume-litert-abi-v1=$app_version"
    fi
    # tmpfiles.d: the setgid root:video lock directory for the IR-emitter
    # exclusion locks (#542). The daemon's bounding set has no CAP_CHOWN, so
    # the group must be inherited at creation, not corrected in-process.
    # irlume.install applies it before any daemon start.
    install -Dm0644 packaging/tmpfiles.d/irlume.conf "$pkgdir/usr/lib/tmpfiles.d/irlume.conf"
    # udev: descriptor-attested YUYV IR nodes without illumination records lose
    # the seat-user uaccess tag (#1069, ADR-0031 section 4); applies at the
    # next plug or boot.
    install -Dm0644 packaging/udev/72-irlume-ir-nodes.rules "$pkgdir/usr/lib/udev/rules.d/72-irlume-ir-nodes.rules"
    # AppArmor profile for the daemon. Arch does not run AppArmor by default, so
    # it sits inert unless the user boots with `lsm=...,apparmor`; irlume.install
    # loads it only when apparmor_parser is present. The profile confines the
    # /usr/bin/irlumed binary (same path Arch installs to) and already covers the
    # system onnxruntime under /usr/lib, so no Arch-specific variant is needed.
    install -Dm0644 packaging/apparmor/usr.bin.irlumed "$pkgdir/etc/apparmor.d/usr.bin.irlumed"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    # The machine-API contract, beside the engine that implements it: a consumer
    # validating our JSON should never have to guess which schema this build speaks.
    install -Dm0644 schemas/machine-api-v1.schema.json "$pkgdir/usr/share/irlume/schemas/machine-api-v1.schema.json"
    local docdir=docs/reference
    # Released tags from before the docs move still use the flat layout.
    if [[ ! -d $docdir ]]; then
        docdir=docs
    fi
    install -Dm0644 "$docdir/MACHINE-API.md" "$pkgdir/usr/share/doc/$pkgname/MACHINE-API.md"
    install -Dm0644 "$docdir/INTEGRATION.md" "$pkgdir/usr/share/doc/$pkgname/INTEGRATION.md"
}

package_irlume-kcm-git() {
    pkgdesc="Plasma System Settings module for irlume: read-only status, health and launch actions (nightly: builds main)"
    depends=("irlume-git=${pkgver}" 'qt6-declarative' 'kcmutils' 'kio' 'kirigami')
    provides=("irlume-kcm=${pkgver}")
    conflicts=('irlume-kcm')
    cd "$srcdir/irlume"
    DESTDIR="$pkgdir" cmake --install kcm-build
}
