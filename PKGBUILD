# Maintainer: jabla <jabla3000@duck.com>
# Contributor: Youcef <youcef.nafa@gmail.com>
# Contributor: Evert <evorster at gmail dot com>
# Builds Hermes Agent from the upstream release tag into /opt/hermes-agent.
# Upstream pins a large, partly native Python dependency set. uv's relocatable
# venv keeps it usable after makepkg moves it under /opt. The local files
# (keep-venv-interpreter.patch, system-browser-fallback.patch,
# packaged-desktop-launch.patch, gateway-unit-identity.patch, system-tools.py,
# hermes_agent_env.py, hermes-agent-gateway.hook, hermes-agent-gateway-restart)
# are the same files as in hermes-agent-bin, whose CI builds this PKGBUILD
# under that name (https://github.com/jabla/hermes-agent-bin).
pkgname=hermes-agent
_pkgver_tag=v1.1.3
_commit=2973acab88a1580343b65a9811748f0c3e14840f
_tagver=${_pkgver_tag#v}           # tag without the leading v: GitHub strips it from the archive dir
_optname=hermes-agent              # fixed install dir (pkgname-independent, matches source pkg)
_pyver=3.14                        # Arch's python minor. Keep depends=() in step.
_uvmin=0.13.5                      # pm's uv pin (pm/lock.json). check() stops when it moves.
_pnpmver=12.15.0                   # pm's pnpm pin (pm/lock.json). prepare() stops when it moves.
_asrver=0.1.0                      # pm's hermes-asr pin (pm/lock.json). system-tools.py stops when it moves.
# The venv's extras (see build()). system-tools.py records them for pm.
_extras=all,messaging,anthropic,edge-tts,ddgs,doc-extract,keychain,feishu,matrix,matrix-e2ee,teams,google-chat
pkgver=1.1.3
pkgrel=1
pkgdesc="Locally-run AI agent with tool use, web browsing, and automation"
arch=('x86_64')
url='https://github.com/NousResearch/hermes-agent'
license=('MIT')
depends=(
  'python>=3.14' 'python<3.15'   # the minor in _pyver
  # the tools of pm's store (system-tools.py)
  'nodejs>=26' 'npm' "uv>=${_uvmin}" 'ripgrep' 'ffmpeg'
  # the libraries of pm's Chromium (`hermes pm install chromium`)
  'nss' 'at-spi2-core' 'cups' 'libdrm' 'libxkbcommon' 'mesa' 'pango'
  'cairo' 'alsa-lib' 'libxcomposite' 'libxdamage' 'libxrandr'
  'git' 'curl'
)
optdepends=(
  'chromium: system browser for browser_exec (browser.executable_path)'
  'google-chrome: system browser for browser_exec (browser.executable_path, AUR)'
  'brave-bin: system browser for browser_exec (browser.executable_path, AUR)'
  'hermes-agent-desktop-bin: Hermes Desktop for `hermes desktop` (AUR)'
)
makedepends=('rsync')
conflicts=('hermes-agent-bin')
options=('!debug' '!strip')   # package() strips the native libraries itself
source=(
  "hermes-agent-${_tagver}.tar.gz::${url}/archive/refs/tags/${_pkgver_tag}.tar.gz"
  # Local speech-to-text, the static executable pm installs.
  "hermes-asr-${_asrver}.tar.gz::https://github.com/NousResearch/hermes-asr/releases/download/v${_asrver}/hermes-asr-${_asrver}-x86_64-unknown-linux-musl.tar.gz"
  'keep-venv-interpreter.patch'
  'system-browser-fallback.patch'
  'packaged-desktop-launch.patch'
  'gateway-unit-identity.patch'
  'system-tools.py'
  'hermes_agent_env.py'
  'hermes-agent-gateway.hook'
  'hermes-agent-gateway-restart'
)
sha256sums=('25c3f3da5e763a0a825aeac10a0d29e1af77e8dea3b805bcd2371da10a0749b3'
            'f7efdb6136d393e7aa10c6644c199c22484115dd0a5b0828a808db9f4137208c'
            'af26cfa7fddc297385485b8a804c7f0766a80ea7502461ce99814f9b48770fa4'
            'd92802620025d1392b6419e82178ea8c043a03c100e58913ca634e2c96458e67'
            '60a327bb010e9b83b8814073763cbe79fba48d59a7217faa6c10bbbffe56a1e0'
            '87d2de9abc6c3db5f4ad424a305dfa843d2a4d7b415b13c471549057a38a8667'
            'aa00ec87856a7ebd44c515ad10973dbedd8cd046d1ea843a8badc97f6d9437dc'
            'fc51d76f7d4845e28ef9f84edf6571a9abfbac66413a226cdc1c07e586403b96'
            '0e8b4aecdd406c3943215d93b3fb0c84b20bab36f767f8fd8ae20fac24c8e324'
            '686e47f54fc3278e979db8d65b1c11a19dfc85e6aca9cd2e1a5ee0ddec8927ae')
# pnpm as upstream pins it (pm/lock.json): the native executable and the
# launcher package, whose dist/ holds the node-gyp the executable runs, the
# two artifacts pm installs. Only the build runs it.
source_x86_64=(
  "pnpm-exe-${_pnpmver}.tgz::https://registry.npmjs.org/@pnpm/exe.linux-x64/-/exe.linux-x64-${_pnpmver}.tgz"
  "pnpm-${_pnpmver}.tgz::https://registry.npmjs.org/pnpm/-/pnpm-${_pnpmver}.tgz"
)
# The pnpm archives wrap their files in package/. prepare() unpacks them,
# system-tools.py hermes-asr.
noextract=("pnpm-exe-${_pnpmver}.tgz" "pnpm-${_pnpmver}.tgz" "hermes-asr-${_asrver}.tar.gz")
sha256sums_x86_64=('402f7045b1e0587acb1542f18d38afbccb6babf3c7451394e6fb3d9f0160c6ca'
                   'f5173f6127cc505cdb36ec17719fe54a8511c6fd8560c7ceb4bf7c73e3b4458b')

_extract_dir() {
  echo "${srcdir}/hermes-agent-${_tagver}"
}

# The pinned pnpm, laid out like pm's store entry (pm/packages.py, Pnpm).
_pnpm_dir() {
  echo "${srcdir}/pnpm-${_pnpmver}"
}

# Every build tool runs through _run. It gets makepkg's build flags (also in
# prepare(), before makepkg exports them) and the settings below, nothing else
# of the builder's environment: the user's PATH, config files, desktop session
# and variables (UV_*, NODE_OPTIONS, HERMES_*, ...) cannot change the package.
# The pinned pnpm comes first on PATH (node-deps.mjs refuses any other
# version) with its store, metadata cache and state in $srcdir. Each call gets
# an empty home, runtime and temporary directory in $srcdir, removed after the
# call. So temporary files stay where the package is built, not on a /tmp that
# may be a small tmpfs. Caches stay in the builder's cache directory, since
# lockfiles and hashes fix what they hold. git stops at $srcdir instead of
# finding the repository around it.
_run() {
  local var flags=() home rc=0
  for var in CARCH CHOST CPPFLAGS CFLAGS CXXFLAGS LDFLAGS RUSTFLAGS MAKEFLAGS \
             SOURCE_DATE_EPOCH PYTHONHASHSEED; do
    if [[ -v ${var} ]]; then flags+=("${var}=${!var}"); fi
  done
  home="$(mktemp -d "${srcdir}/home.XXXXXX")"
  mkdir "${home}/tmp"
  env -i "${flags[@]}" \
    PATH="$(_pnpm_dir):/usr/bin" LANG=C.UTF-8 TZ=UTC \
    HOME="${home}" XDG_RUNTIME_DIR="${home}" TMPDIR="${home}/tmp" \
    XDG_CACHE_HOME="${XDG_CACHE_HOME:-${HOME}/.cache}" \
    GIT_CEILING_DIRECTORIES="${srcdir}" \
    pnpm_config_store_dir="${srcdir}/pnpm-cache/store" \
    pnpm_config_cache_dir="${srcdir}/pnpm-cache/cache" \
    pnpm_config_state_dir="${srcdir}/pnpm-cache/state" \
    pnpm_config_update_notifier=false \
    "$@" || rc=$?
  rm -rf "${home}"
  return "${rc}"
}

prepare() {
  cd "$(_extract_dir)"

  # The archive's mtimes are the upstream commit time. Record it before a
  # patch can change pyproject.toml. package() writes it into the stamp.
  stat -c %Y pyproject.toml > "${srcdir}/commit-date"

  # --fuzz=0: a hunk whose context drifted must fail loudly instead of being
  # applied at a guessed location (offsets are still accepted).
  patch --batch --fuzz=0 -Np1 -i "${srcdir}/keep-venv-interpreter.patch"
  patch --batch --fuzz=0 -Np1 -i "${srcdir}/system-browser-fallback.patch"
  patch --batch --fuzz=0 -Np1 -i "${srcdir}/packaged-desktop-launch.patch"
  patch --batch --fuzz=0 -Np1 -i "${srcdir}/gateway-unit-identity.patch"

  # The executable and the launcher's dist/ in one directory, as pm unpacks
  # them.
  local pin
  pin="$(_run node -p 'require("./pm/lock.json").packages.pnpm.version')"
  if [[ "${pin}" != "${_pnpmver}" ]]; then
    printf 'ERROR: upstream pins pnpm %s (pm/lock.json), PKGBUILD downloads %s: move _pnpmver and sha256sums_x86_64\n' "${pin}" "${_pnpmver}"
    return 1
  fi
  rm -rf "$(_pnpm_dir)"
  mkdir -p "$(_pnpm_dir)"
  bsdtar -xf "${srcdir}/pnpm-exe-${_pnpmver}.tgz" -C "$(_pnpm_dir)" --strip-components 1
  bsdtar -xf "${srcdir}/pnpm-${_pnpmver}.tgz" -C "$(_pnpm_dir)" --strip-components 1 package/dist
}

build() {
  cd "$(_extract_dir)"

  # @tailwindcss/vite reads .gitignore files up to the enclosing repository.
  # An empty .git directory stops that search at this tree.
  [ ! -d .git ] && mkdir .git

  # Upstream's install of a product's workspaces (scripts/build/node-deps.mjs):
  # the frozen lockfile, whose release-age gate upstream's CI checked when it
  # wrote the lock (--trust-lockfile). The bundles need no dependency build
  # scripts.
  _run pnpm install --frozen-lockfile --trust-lockfile --prod=false --ignore-scripts \
    --filter '{./web}...' --filter '{./ui-tui}...'
  _run pnpm --dir web run build
  _run pnpm --dir ui-tui run build:ink
  _run pnpm --dir ui-tui run build
  # The browser-hosted desktop (`hermes webapp`). HERMES_WEBAPP_DIST makes
  # hermes serve this bundle instead of building one into the root-owned
  # tree. Its private pnpm workspace (.build/) stays out of the package.
  _run node apps/desktop/scripts/build-webapp.mjs

  # The venv runs on Arch's python. A venv only works on the minor version
  # it was built for, so depends=() pins it: when Arch moves python to the
  # next minor, pacman holds that update back until this package follows
  # (to the new minor if upstream supports it, else to a bundled CPython).
  _run UV_PYTHON_DOWNLOADS=never uv venv \
    --clear \
    --python "/usr/bin/python${_pyver}" \
    --relocatable \
    venv
  # Lazy installs are off for the root-owned venv, so the extras users
  # commonly hit ship here: anthropic (Anthropic provider), edge-tts (default
  # TTS), ddgs (free web search), doc-extract, keychain (`hermes vault key
  # migrate --to keychain`), matrix-e2ee (Matrix encryption) and the gateways
  # beyond messaging. The documents extras stay out: skills build their own
  # side environment (`hermes pm environment documents`).
  _run UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT="$PWD/venv" \
    uv sync --locked --no-dev --no-install-project --extra "${_extras}"
}

check() {
  cd "$(_extract_dir)"

  test -s hermes_cli/web_dist/index.html
  test -s ui-tui/dist/entry.js
  test -s apps/desktop/dist-webapp/index.html
  _run PYTHONPATH="$PWD" venv/bin/python -c \
    'import hermes_cli.main, anthropic, edge_tts, ddgs, keyring, lark_oapi, mautrix, vodozemac'

  # pm runs the system uv from the system-tools store. Plugins with Python
  # dependencies make it re-resolve uv.lock, which an older uv than pm's pin
  # can fail. depends=() asks for at least the pin. This check stops the
  # build when upstream raises it.
  local uv_pin
  uv_pin="$(_run venv/bin/python -c 'import json, sys; print(json.load(open(sys.argv[1]))["packages"]["uv"]["version"])' pm/lock.json)"
  if (( $(vercmp "${uv_pin}" "${_uvmin}") > 0 )); then
    printf 'ERROR: pm pins uv %s, depends=() asks for uv>=%s: raise _uvmin\n' "${uv_pin}" "${_uvmin}"
    return 1
  fi
}

package() {
  cd "$(_extract_dir)"

  # The same path for both package names, so switching between them is
  # drop-in.
  _optdir="$pkgdir/opt/${_optname}"
  install -d "$_optdir"

  rsync -a --exclude='__pycache__' --exclude='.git' \
    --exclude='node_modules' --exclude='web/src' \
    --exclude='web/package.json' \
    --exclude='web/vite.config.ts' --exclude='web/tsconfig*.json' \
    --exclude='web/README.md' \
    --exclude='ui-tui/src' --exclude='/ui-tui/dist' \
    --exclude='scripts/tests' --exclude='scripts/install.*' \
    --exclude='/scripts/ci/catalog_core_imports' \
    --exclude='/build' --exclude='/tests' --exclude='/.build' \
    . "$_optdir/"

  # The web build's receipt records an input by its absolute build path.
  # Point it at the installed tree.
  sed -i "s|$(_extract_dir)|/opt/${_optname}|g" "$_optdir/hermes_cli/web_dist/hermes-build.json"

  # `hermes --version` reads its version from this stamp (pyproject.toml
  # says 0.0.0). "external" keeps hermes from syncing the root-owned venv.
  # The commit time comes from prepare().
  _run venv/bin/python scripts/write_install_stamp.py \
    --output "$_optdir/install-stamp.json" \
    --commit "$_commit" \
    --commit-date "$(<"${srcdir}/commit-date")" \
    --base-version "$pkgver" \
    --distance 0 \
    --source aur \
    --update-mechanism external
  # `distribution` names the steward that owns the tree. `hermes update` then
  # refuses with "managed by pacman" before it tries to lock the root-owned
  # tree. The script only offers upstream's own stewards. The runtime takes
  # any name. `runtimeDir` points pm at the system-tools store below. The
  # runtime resolves it as given (not relative to the stamp), so it is
  # absolute.
  _run venv/bin/python - "$_optdir/install-stamp.json" "/opt/${_optname}/system-store/tools" <<'PY'
import json, sys
path, store = sys.argv[1:]
with open(path, encoding="utf-8") as f:
    stamp = json.load(f)
stamp["distribution"] = "pacman"
stamp["runtimeDir"] = store
with open(path, "w", encoding="utf-8") as f:
    json.dump(stamp, f, indent=2)
    f.write("\n")
PY

  # pm's store of the tools depends=() provides: symlinks into /usr/bin under
  # the pins of pm/lock.json, hermes-asr and the venv's extras (see
  # system-tools.py).
  _run venv/bin/python -B "$srcdir/system-tools.py" "$_optdir" "$_optdir/system-store/tools" "${_extras}" \
    "$srcdir/hermes-asr-${_asrver}.tar.gz"

  # The prebuilt TUI where hermes looks first. Without it hermes would try a
  # pnpm build in the root-owned tree.
  _tuidir="$_optdir/hermes_cli/tui_dist"
  install -d "$_tuidir"
  cp -a ui-tui/dist/. "$_tuidir/"
  # The bundle is an ES module. Upstream's builds put this package.json
  # beside it (scripts/build/tui.mjs). Without it node finds the root
  # package.json, warns MODULE_TYPELESS_PACKAGE_JSON and parses entry.js twice.
  echo '{"type":"module"}' > "$_tuidir/package.json"

  _sitedir="$_optdir/venv/lib/python${_pyver}/site-packages"
  # hermes.pth puts the tree on sys.path and sets the package's environment
  # (hermes_agent_env.py) in every python of the venv.
  install -m644 "$srcdir/hermes_agent_env.py" "$_sitedir/"
  {
    echo "import sys; sys.path.insert(0, \"/opt/${_optname}\")"
    echo "import hermes_agent_env"
  } > "$_sitedir/hermes.pth"

  # Bytecode for the whole tree: users cannot write __pycache__ into the
  # root-owned /opt, so without it every start compiles everything again.
  # checked-hash: makepkg resets every mtime to SOURCE_DATE_EPOCH, which
  # would turn timestamp-based .pyc files stale. A .py edited in place still
  # wins over its old .pyc.
  # -s/-p record the installed paths, not $pkgdir, in tracebacks.
  _run "/usr/bin/python${_pyver}" -m compileall -q -j0 \
    --invalidation-mode checked-hash -s "$pkgdir" -p / "$_optdir"

  # makepkg's own strip step inspects each of the ~37k files (about three
  # minutes in CI). Only the venv's native libraries are ELF objects. The
  # name test alone would also catch text files named *.so.
  find "$_optdir" -type f -name '*.so*' -print0 |
    while IFS= read -r -d '' lib; do
      if [ "$(head -c 4 "$lib")" = $'\x7fELF' ]; then
        strip --strip-unneeded "$lib"
      fi
    done

  # Readable for every user: the TUI build leaves ui-tui/dist at mode 700.
  chmod -R a+rX "$_optdir"
  # uv leaves its venv lock world-writable (0666). Only root changes this venv.
  rm -f "$_optdir/venv/.lock"

  install -d "$pkgdir/usr/bin"
  {
    echo "#!/bin/bash"
    echo "unset PYTHONPATH"
    echo "unset PYTHONHOME"
    # Installation launchers answer --print-runtime-command with the
    # interpreter command of their tree as JSON. The desktop app mints its
    # gateway tickets with that interpreter. Upstream's launchers answer
    # through this module. keep-venv-interpreter.patch makes it name the venv
    # python whatever HERMES_HOME says. -I -B as in upstream's launchers: no
    # cwd on sys.path, no bytecode writes.
    echo 'if [[ ${1-} == --print-runtime-command ]]; then'
    echo "  exec /opt/${_optname}/venv/bin/python -I -B -m hermes_cli._launchers" '"$@"'
    echo 'fi'
    # Upstream's launchers run another module with --run-module <module>
    # (the desktop app's default-plugins preflight). -P as there: no cwd on
    # sys.path.
    echo 'if [[ ${1-} == --run-module ]]; then'
    echo '  [[ ${2-} =~ ^[A-Za-z_][A-Za-z0-9_.]*$ ]] || { echo "hermes: --run-module needs a module" >&2; exit 2; }'
    echo '  module=$2'
    echo '  shift 2'
    echo "  exec /opt/${_optname}/venv/bin/python -P -m" '"$module" "$@"'
    echo 'fi'
    echo "exec /opt/${_optname}/venv/bin/python -m hermes_cli.main" '"$@"'
  } > "$pkgdir/usr/bin/hermes"

  chmod 755 "$pkgdir/usr/bin/hermes"

  # A service that outlives an upgrade keeps the old code: pacman restarts
  # the running ones (the script says how).
  install -Dm644 "${srcdir}/hermes-agent-gateway.hook" \
    "$pkgdir/usr/share/libalpm/hooks/hermes-agent-gateway.hook"
  install -Dm755 "${srcdir}/hermes-agent-gateway-restart" \
    "$pkgdir/usr/share/libalpm/scripts/hermes-agent-gateway-restart"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
