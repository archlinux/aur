# Maintainer: Robin Trioux <robin@trioux.eu>
# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=mistral-vibe
pkgver=3.2.10
pkgrel=1
pkgdesc='Minimal CLI coding agent by Mistral'
arch=('x86_64')
url='https://github.com/mistralai/mistral-vibe'
license=(Apache-2.0)
depends=(
    "python"
    "python-agent-client-protocol"
    "python-anyio"
    "python-authlib"
    "python-brotli"
    "python-cachetools"
    "python-certifi"
    "python-charset-normalizer"
    "python-croniter"
    "python-dateutil"
    "python-dotenv"
    "python-filelock"
    "python-gitpython"
    "python-giturlparse"
    "python-google-auth"
    "python-httpx2"
    "python-jeepney"
    "python-jsonpatch"
    "python-jsonpointer"
    "python-joserfc"
    "python-keyring"
    "python-markdownify"
    "python-mcp"
    "python-mcp-types"
    "python-miniaudio"
    "python-mistralai"
    "python-opentelemetry-api"
    "python-opentelemetry-exporter-otlp"
    "python-opentelemetry-sdk"
    "python-opentelemetry-semantic-conventions"
    "python-pydantic"
    "python-pydantic-settings"
    "python-rfc8785"
    "python-secretstorage"
    "python-sentry_sdk"
    "python-setproctitle"
    "python-socksio"
    "python-tomlkit"
    "python-tree-sitter"
    "python-tree-sitter-bash"
    "python-truststore"
    "python-uuid-utils"
    "uvicorn"
    "python-watchfiles"
    "python-websockets"
    "python-yaml"
)
# Since 3.2.0 the Rust TUI ships the voice feature on Linux: the vendored
# miniaudio (compiled by vibe/cli-rust/build.rs) dlopens libasound or
# libpulse at runtime, so both are optional at run time and none is needed
# at build time.
optdepends=(
    "alsa-lib: voice dictation and read-aloud (ALSA)"
    "libpulse: voice dictation and read-aloud (PulseAudio)"
)
# Upstream switched from hatchling to a custom maturin-based build backend in
# v2.25.8: building the wheel now also compiles the Rust harness extension and
# the vibe-rs TUI, and links the Linux build with the zig cc shim. `uv build`
# resolves the PEP 517 build requirements (maturin, ziglang) itself; rustc and
# cargo come from the system toolchain.
makedepends=(
    "git"
    "uv"
    "rust>=1.97"
    "python-installer"
)
checkdepends=(
    "uv"
)
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('9743d5c4343ce5b75bcb8d0ba0d693b627066f385a6f4c15bf136d0624fa6f0d')

prepare() {
    cd "$pkgname"
    # The shared test servers and stubs create their homes with
    # tempfile.mkdtemp(dir="/tmp") to keep their Unix socket paths short
    # (104 bytes on macOS). On Linux that pins those homes to /tmp, and a
    # shared home hosts every session log, recording and plugin cache of
    # the thousands of app-server tests that run against it - the single
    # largest scratch consumer of the suite, far more than what follows
    # TMPDIR. With /tmp as a tmpfs (the Arch default) the homes overflow
    # it mid-suite with "No space left on device" even when TMPDIR points
    # elsewhere (see the TMPDIR export in check()). Drop the dir=
    # argument so mkdtemp falls back to tempfile.gettempdir(), which
    # honors TMPDIR; the check() scratch prefix is short enough for every
    # socket path limit.
    sed -i \
        -e 's|mkdtemp(prefix="vs-", dir="/tmp")|mkdtemp(prefix="vs-")|' \
        -e 's|mkdtemp(prefix="vibe-sb-", dir="/tmp")|mkdtemp(prefix="vibe-sb-")|' \
        -e 's|mkdtemp(prefix="vsbt-", dir="/tmp")|mkdtemp(prefix="vsbt-")|' \
        tests/app_server/_shared_servers.py \
        tests/app_server/test_peer_process.py \
        tests/stubs/fake_agent_server.py \
        tests/scripts/perf/test_perf_socket_client.py
}

build() {
    cd "$pkgname"
    # Match the official Linux wheels from upstream release.yml: since 3.2.0
    # they are built with the default cargo features, so voice is compiled
    # in. The voice feature no longer links ALSA at build time (cpal was
    # replaced by the vendored miniaudio, compiled by vibe/cli-rust/build.rs
    # through the cc crate) and dlopens libasound/libpulse at runtime (see
    # optdepends), so no audio packages are needed to build. CARGO_BUILD_FLAGS
    # is still read by the upstream build backend (build_backend/
    # maturin_backend.py, _stage_rust_cli) and forwarded to cargo, but
    # upstream no longer sets it for Linux wheels and neither do we.

    # The native C archives built by onig_sys / aws-lc-sys get linked into
    # vibe-rs. Two user-environment things break that final link with
    # "undefined symbol: onig_* / aws_lc_*" errors, so neutralize both:
    #
    # Rust 1.90 (2025-08) made lld the default linker on x86_64 Linux via the
    # "lld" linker feature. The bundled rust-lld fails to link the native
    # static archives produced by the onig_sys / aws-lc-sys build scripts
    # (undefined onig_* / aws_lc_* symbols), a widely reported 1.90
    # regression. Note: -C link-self-contained=-linker is NOT the right fix
    # here — it only drops the bundled gcc-ld shims while keeping
    # -fuse-ld=lld, so cc then looks for a system ld.lld that Arch does not
    # ship ("collect2: cannot find 'ld'"). The stabilized opt-out below
    # disables the lld feature entirely so cc links with ld.bfd, as upstream
    # CI did before 1.90.
    export RUSTFLAGS="${RUSTFLAGS:+$RUSTFLAGS }-C linker-features=-lld"

    local _uv
    _uv="$(command -v uv)"
    export PATH="/usr/local/bin:/usr/bin:/bin"
    unset RUSTC RUSTDOCFLAGS RUSTUP_HOME RUSTUP_TOOLCHAIN
    export CARGO_HOME="${srcdir}/cargo-home"
    mkdir -p "$CARGO_HOME"
    # Sanitize the makepkg toolchain flags for the C compilers the build
    # drives (the onig_sys / aws-lc-sys build scripts of vibe-rs, and since
    # 3.2.0 the vendored miniaudio.c of the voice feature). -flto
    # leaves native archives the final link cannot use (see the RUSTFLAGS
    # note above). Since v3.0 the vibe-rs build links through the zig cc
    # shim (clang), which rejects the GCC-ism -mtune=generic with "unknown
    # target CPU"; generic is the default tune for both gcc and clang, so
    # dropping it is a no-op otherwise. The zig cc shim also does not
    # recognize -march=x86-64, so strip that as well.
    #
    # Since 3.2.1 (Cargo.lock bump of the cc crate 1.4.4 -> 1.11.3) the -O
    # flags must go too. jitterentropy-base.c (vendored in aws-lc-sys
    # 0.45.0) must compile at -O0 and #errors otherwise; aws-lc-sys guards
    # this by rewriting the CFLAGS env vars right before its compile, but
    # cc 1.11.3 freezes a snapshot of the environment in each cc::Build
    # when it is first used — which happens before that guard runs — so
    # makepkg's -O2 survives as the last -O on the command line and the
    # build fails. Dropping -O entirely is safe: cargo passes OPT_LEVEL=3
    # to build scripts, so cc still compiles every other C/C++ file at -O3,
    # which is also what the official upstream wheels get (their CI builds
    # with no injected CFLAGS at all). Exporting the sanitized values into
    # every CFLAGS spelling cc consults also overrides any raw -O2 that
    # reaches the build through a target- or kind-prefixed variable.
    CFLAGS="$(sed -E 's/-flto(=[^ ]+)?//g; s/-mtune=generic//g; s/-march=[^ ]+//g; s/-O[0-9a-zA-Z]*//g' <<<"$CFLAGS")"
    CXXFLAGS="$(sed -E 's/-flto(=[^ ]+)?//g; s/-mtune=generic//g; s/-march=[^ ]+//g; s/-O[0-9a-zA-Z]*//g' <<<"$CXXFLAGS")"
    LDFLAGS="$(sed -E 's/-flto(=[^ ]+)?//g' <<<"$LDFLAGS")"
    export CFLAGS CXXFLAGS LDFLAGS
    export CFLAGS_x86_64_unknown_linux_gnu="$CFLAGS"
    export CXXFLAGS_x86_64_unknown_linux_gnu="$CXXFLAGS"
    export HOST_CFLAGS="$CFLAGS" HOST_CXXFLAGS="$CXXFLAGS"
    export TARGET_CFLAGS="$CFLAGS" TARGET_CXXFLAGS="$CXXFLAGS"
    "$_uv" build --wheel --python /usr/bin/python3 --out-dir dist
}

check() {
    cd "$pkgname"
    uv sync
    # The suite's scratch space must live on the build disk, in a place
    # that is neither inside a git checkout nor under $HOME. Why the disk:
    # pytest's tmp_path factories alone hold ~3.5G for the whole session,
    # and since 3.2.4 the grown app-server / backend-contract tests (the
    # both-runtimes ones spawn the Python app server and the vibe-rs TUI
    # per test) transiently write far more through the runtimes' session
    # dirs, which live under the system temp dir. Arch mounts /tmp as a
    # tmpfs (half of RAM by default) and a 16G one overflows mid-suite
    # with "No space left on device", turning every remaining test into a
    # teardown error; upstream CI never sees this because its /tmp is
    # disk-backed. Why not $srcdir or $HOME: dozens of tests walk up from
    # their tmp cwd expecting a neutral sandbox - inside the AUR checkout
    # they find its .git and report a repository root where the tests
    # expect none (GitStatus, build-id, worktree, repository-root tests),
    # and under $HOME the project-config walk-up finds the builder's real
    # ~/.vibe/config.toml (config-layer tests). /var/tmp sits on the root
    # filesystem, outside every checkout and outside $HOME. pytest's
    # factory, Python's tempfile and the Rust std::env::temp_dir() of the
    # runtimes all honor TMPDIR, and the few tests that hardcode /tmp as a
    # workdir or for tiny mkdtemp() server dirs do not care where TMPDIR
    # points. A successful check() removes the directory below; a failed
    # one leaves it behind for inspection.
    export TMPDIR="$(mktemp -d /var/tmp/mistral-vibe-check.XXXXXX)"
    # The build environment has no D-Bus session bus, so keyring's
    # SecretService backend blocks indefinitely on every lookup (e.g. during
    # ACP initialize and CLI onboarding), which times out the e2e and ACP
    # tests. Force a backend that never contacts D-Bus. Since 3.2.3 that must
    # be the "fail" backend, not the "null" one used before:
    # vibe/utils/keyring.py (_delete_password) now refuses to delete through
    # the null backend (it treats it as "no usable backend" and raises
    # NoKeyringError), which broke the new cross-process logout tests in
    # tests/setup/auth/ whose child processes inherit this variable.
    # has_keyring_backend() (vibe/utils/token_store.py) treats fail and null
    # identically (no backend -> file-store fallback), and the fail backend
    # raises NoKeyringError instead of returning None, which every vibe caller
    # already handles as a missing backend.
    export PYTHON_KEYRING_BACKEND=keyring.backends.fail.Keyring

    # The suite asserts on the English stderr text of failing coreutils
    # subprocesses (e.g. tests/app_server/test_unified_tool_projection.py
    # expects "grep: missing-dir: No such file or directory"), so a
    # translated builder locale breaks those tests.
    export LC_MESSAGES=C

    # The OIDC flow auto-selection (vibe/setup/auth/_oidc_config.py,
    # resolve_oidc_flow) reads the ambient DISPLAY/WAYLAND_DISPLAY, and the
    # new-in-3.2.1 tests/setup/auth/test_oidc_device_flow.py expects the
    # headless runner of upstream CI: a display leaked from the builder's
    # graphical session makes the auto mode pick the browser flow and fails
    # test_device_flow_auto_selected_over_ssh_and_overridable_to_browser.
    # Run the suite headless, like upstream CI does.
    unset DISPLAY WAYLAND_DISPLAY

    # These tests exercise scripts/install.sh and assume no `vibe`/`uv`
    # binary in /usr/bin or /bin. They fail on a builder that already has
    # system-wide installs (which this package itself provides). Skip them.
    # test_update_detects_the_uv_tool_when_color_is_forced (new in 3.1.5)
    # exposes /usr/bin/vibe in the same way: install.sh then takes the
    # "another vibe in PATH" branch and never prints the expected
    # `export PATH=...` line to stderr.
    # test_git_bash_fixes_only_its_drive_and_temp_mounts computes its
    # expected value from tempfile.gettempdir() when the test module is
    # imported, and the function under test calls gettempdir() again at
    # run time. Under pytest-xdist those two disagree once TMPDIR is moved
    # off /tmp (see the TMPDIR export above): the baked /tmp/out.log
    # expectation no longer matches the live value, and the parameter
    # fails deterministically. Deselect the whole test: its other
    # parameters never consult gettempdir() and this one only asserts
    # that git-bash's /tmp maps to the system temp dir.
    local deselect=(
        --deselect tests/app_server/test_unified_permissions.py::test_git_bash_fixes_only_its_drive_and_temp_mounts
        --deselect tests/test_install_script.py::test_install_reports_missing_path_for_uv_tool_bin
        --deselect tests/test_install_script.py::test_install_fails_when_vibe_not_in_uv_tool_dir
        --deselect tests/test_install_script.py::test_install_pins_the_gil_build_of_python_314
        --deselect tests/test_install_script.py::test_install_seeds_a_managed_gil_python_when_the_pinned_request_fails
        --deselect tests/test_install_script.py::test_install_makes_uv_trust_the_system_certificate_store
        --deselect tests/test_install_script.py::test_install_keeps_an_explicit_uv_system_certs_choice
        --deselect tests/test_install_script.py::test_install_keeps_a_legacy_uv_native_tls_choice
        --deselect tests/test_install_script.py::test_update_detects_the_uv_tool_when_color_is_forced
        # test_posix_hook_uses_posix_spawn_off_event_loop (new in 3.2.10)
        # asserts that run_hook_command spawns hooks through os.posix_spawn
        # with setsid=True. uv sync follows the repo's .python-version pin
        # (3.12) and runs the suite on uv's portable CPython build, which is
        # compiled against an old glibc baseline without POSIX_SPAWN_SETSID:
        # os.posix_spawn(setsid=True) raises NotImplementedError there, and
        # vibe/utils/_posix_spawn.py (_invoke_posix_spawn) legitimately falls
        # back to setpgroup=0, so the spy never records a setsid kwarg and
        # the test fails (KeyError: 'setsid' in a full-suite xdist worker
        # where the fallback flag is already set, assert len(calls) == 1 in
        # isolation). Upstream CI passes because the setup-python 3.12 build
        # has setsid support, and so does Arch's system Python 3.14 (the
        # runtime the installed wheel actually uses); only uv's portable
        # 3.12 lacks it. The hook path itself keeps working through the
        # fallback. Deselect until upstream skips the test when setsid is
        # unavailable or the suite runs on a Python build that has it.
        --deselect tests/app_server/test_hook_process.py::test_posix_hook_uses_posix_spawn_off_event_loop
    )

    # Run test suite in parallel, skip deselected and any e2e tests.
    # e2e tests are skipped in the AUR build as they require a specific environment
    # and are known to be flaky (timeout issues, TUI interaction, etc.)
    uv run pytest -n4 --timeout=60 "${deselect[@]}" --ignore=tests/e2e
    # The tests spawn real runtimes whose plugin caches install read-only
    # files inside read-only directories; make the directories writable
    # again so the scratch tree can be removed.
    find "$TMPDIR" -type d -exec chmod u+w {} +
    rm -rf "$TMPDIR"
}

package() {
    cd "$pkgname"
    # Pin the wheel to this pkgver: makepkg reuses the src tree across
    # updates, so a stale dist/*.whl from the previous version would
    # otherwise collide in python-installer with a FileExistsError.
    local _whl=("dist/mistral_vibe-${pkgver}"-*.whl)
    # The wheel ships entry_points.txt (vibe, vibe-acp, vibe-app-server):
    # python-installer generates the /usr/bin scripts, including /usr/bin/vibe,
    # which imports vibe.cli.launcher:main and execs the bundled vibe-rs TUI.
    python -m installer --destdir="$pkgdir" "${_whl[@]}"
}
