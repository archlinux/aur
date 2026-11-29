# Maintainer: Albert Alvarez Estelles <114157589+kukapu@users.noreply.github.com>

pkgname=wispr-flow-hyprland
pkgver=1.6.1655
pkgrel=1
pkgdesc='Unofficial Wispr Flow desktop client packaged for Omarchy 4 (Hyprland Lua) on Arch'
arch=('x86_64')
url='https://github.com/kukapu/whsprflow-arch'
license=('0BSD AND BSD-3-Clause AND CC-BY-SA-3.0 AND LicenseRef-Proprietary AND MIT AND Unlicense')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'coreutils'
  'dbus'
  'expat'
  'gawk'
  'glib2'
  'glibc'
  'grep'
  'gtk3'
  'hicolor-icon-theme'
  'hyprland'
  'jq'
  'less'
  'libcups'
  'libgcc'
  'libpulse'
  'libsecret'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nodejs'
  'nspr'
  'nss'
  'pango'
  'systemd'
  'systemd-libs'
  'util-linux'
  'wl-clipboard'
  'xdg-utils'
  'xorg-xwayland'
)
makedepends=('asar' 'python' 'unzip')
optdepends=('uwsm: managed Hyprland autostart with wispr-flow --autostart')
provides=("wispr-flow=${pkgver}")
conflicts=('wispr-flow')
options=('!strip' '!debug')
install=wispr-flow-hyprland.install

_support_commit='b32ecfae1da4072a94f6640acdce0987ad23f995'
_port_commit='ed9d3460abafe7b1a070cdf64ae249bec505b098'
_electron_version='43.8.13'
_nupkg="WisprFlow-${pkgver}-full.nupkg"
_electron_zip="electron-v${_electron_version}-linux-x64.zip"
_sqlite="node_sqlite3-${CARCH}.node"
_onnx_version='1.31.1'
_onnx_tar="onnxruntime-node-${_onnx_version}.tgz"
# The npm tarball omits ONNX Runtime's license and third-party notices.
_onnx_notices="onnxruntime-${_onnx_version}-cp312-cp312-manylinux_2_28_x86_64.whl"

source=(
  "${pkgname}-support-${_support_commit}.tar.gz::https://codeload.github.com/kukapu/whsprflow-arch/tar.gz/${_support_commit}"
  "${pkgname}-port-${_port_commit}.tar.gz::https://codeload.github.com/wispr-flow-linux/wispr-flow-linux/tar.gz/${_port_commit}"
  "${_nupkg}::https://dl.wisprflow.com/wispr-flow/win32/x64/${_nupkg}"
  "${_electron_zip}::https://github.com/electron/electron/releases/download/v${_electron_version}/${_electron_zip}"
  "${_sqlite}::https://github.com/wispr-flow-linux/native-modules/releases/download/native-v1/${_sqlite}"
  "${_onnx_tar}::https://registry.npmjs.org/onnxruntime-node/-/${_onnx_tar}"
  "${_onnx_notices}::https://files.pythonhosted.org/packages/eb/27/c6a823bac55b2977bea2027c3ec9393a2c1002cb9a09eb40354563e02730/${_onnx_notices}"
  'wispr-flow.desktop'
  '70-wispr-flow-input.rules'
)
noextract=("${_nupkg}" "${_electron_zip}" "${_onnx_tar}" "${_onnx_notices}")
sha256sums=(
  'b813e324eff57f1702a83fe4c4d99532c172b0eafbfee6729ad69f0ad68d8582'
  'e13538472b04117b60e9f5f4c8a62e14f2d399700428fcc84468a633b8146c1f'
  '2e4f495037930663b19edad4e920b833443e387ee203de896d8df8d98864253c'
  'eeffe4c07910744a3548adf718e54a8275c067c66d734901788967466830ad11'
  'c9bd0419f77efb3b5d3a691fda04e265f740ad8dc195f0b56003cdeac92e9a34'
  'd7a3de2b1bba92614abc74af909cc0ba4f4dd5347735418794edeb58cfef2d22'
  '1f3dea47f2f0e5117c2404cea7d21fd253ae7836a3bf167a501cdfbb2600d536'
  '3b65d10698a9c944c5494cfd9a5fa3f04dd7b5a02f8fce0ace9333b6f1646ba5'
  '3d7d9cab9b2af22cfd60b0dd965ff1b0f6e315e03c203add9f9646ae320bb97d'
)

build() {
  local support_dir="$srcdir/whsprflow-arch-${_support_commit}"
  local port_dir="$srcdir/wispr-flow-linux-${_port_commit}"

  rm -rf -- "$srcdir/runtime"
  "$support_dir/scripts/assemble-app.sh" \
    --version "$pkgver" \
    --nupkg "$srcdir/${_nupkg}" \
    --electron-zip "$srcdir/${_electron_zip}" \
    --sqlite "$srcdir/${_sqlite}" \
    --onnx-tar "$srcdir/${_onnx_tar}" \
    --onnx-notices "$srcdir/${_onnx_notices}" \
    --helper "$support_dir/assets/wispr-flow-linux-helper-${CARCH}" \
    --port-dir "$port_dir" \
    --output-dir "$srcdir/runtime" \
    --asar-bin /usr/bin/asar
}

check() {
  local support_dir="$srcdir/whsprflow-arch-${_support_commit}"
  local app_asar="$srcdir/runtime/resources/app.asar"
  local sqlite="$srcdir/runtime/resources/app.asar.unpacked/.webpack/main/native_modules/build/Release/node_sqlite3.node"
  local helper="$srcdir/runtime/resources/Release/wispr-flow-linux-helper"
  local check_app="$srcdir/check-app"
  local asar_files="$srcdir/asar-files.txt"
  local smoke_root="$srcdir/wrapper-smoke"
  local smoke_output

  [[ $(< "$srcdir/runtime/app-version") == "$pkgver" ]]
  printf '%s  %s\n' \
    '5f069506ccf51964f05ba6b06b7a1bfbb42cd2a5d64437c965abba628c4b45b0' \
    "$helper" | sha256sum -c -
  printf '%s  %s\n' \
    'c9bd0419f77efb3b5d3a691fda04e265f740ad8dc195f0b56003cdeac92e9a34' \
    "$sqlite" | sha256sum -c -

  /usr/bin/asar list "$app_asar" > "$asar_files"
  if grep -qE 'crypt32-|[.]orig$' "$asar_files"; then
    printf 'El ASAR contiene modulos crypt32 o copias de los parches.\n' >&2
    return 1
  fi
  rm -rf -- "$check_app"
  /usr/bin/asar extract "$app_asar" "$check_app"
  [[ $(node -e 'process.stdout.write(require(process.argv[1]).version)' \
    "$check_app/package.json") == "$pkgver" ]]
  node - "$check_app" "$srcdir/runtime/resources/fasttext" <<'JS'
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')

async function check() {
  const [app, fasttext] = process.argv.slice(2)
  const ort = require(path.join(app, 'node_modules', 'onnxruntime-node'))
  // One float input and output connected by an ONNX Identity node.
  const model = Buffer.from(
    'CAg6UwocCgZzYW1wbGUSCGlkZW50aXR5IghJZGVudGl0eRIFc21va2VaFAoGc2FtcGxlEgoKCAgBEgQKAggBYhYKCGlkZW50aXR5EgoKCAgBEgQKAggBQgIQDQ==',
    'base64',
  )
  const session = await ort.InferenceSession.create(model, { executionProviders: ['cpu'] })
  try {
    const { identity } = await session.run({ sample: new ort.Tensor('float32', [2.5], [1]) })
    assert.deepEqual([...identity.data], [2.5])
  } finally {
    await session.release()
  }

  const wasm = await require(path.join(fasttext, 'fasttext_wasm.cjs'))({
    print: () => {}, printErr: () => {},
  })
  const weights = fs.readFileSync(path.join(fasttext, 'lid.176.ftz'))
  wasm.FS.writeFile('/lid.176.ftz', weights)
  const classifier = new wasm.FastText()
  classifier.loadModel('/lid.176.ftz')
  const predictions = classifier.predict('Esta frase está escrita en español.', 1, 0)
  try {
    assert.equal(predictions.get(0)[1], '__label__es')
  } finally {
    predictions.delete()
    classifier.delete()
  }
  console.log('ONNX CPU and fastText language identification passed.')
}

check().catch(error => {
  console.error(error)
  process.exitCode = 1
})
JS
  local main_bundle="$check_app/.webpack/main/index.js"
  local marker
  for marker in \
    WISPR_LINUX_DEEPLINK_QUEUE \
    WISPR_LINUX_WARM_DEEPLINK \
    WISPR_LINUX_HIDE_STATUS_WINDOW_SHOW \
    WISPR_LINUX_HIDE_STATUS_WINDOW_DICTATION \
    WISPR_LINUX_LOCAL_START_SOUND \
    WISPR_LINUX_LOCAL_STOP_SOUND \
    WISPR_LINUX_COMPACT_STATUS_WINDOW \
    WISPR_LINUX_TRANSIENT_STATUS_HIDE \
    WISPR_LINUX_STATUS_ZOOM \
    WISPR_LINUX_STATUS_GEOMETRY \
    WISPR_LINUX_STATUS_INTERACTIVE \
    WISPR_LINUX_STATUS_HITTEST \
    WISPR_LINUX_STATUS_TOUR
  do
    grep -qF "$marker" "$main_bundle"
  done

  rm -rf -- "$smoke_root"
  mkdir -p "$smoke_root/usr/lib" "$srcdir/check-home" "$srcdir/check-config"
  ln -s "$srcdir/runtime" "$smoke_root/usr/lib/wispr-flow"
  smoke_output="$(
    HOME="$srcdir/check-home" \
    XDG_CONFIG_HOME="$srcdir/check-config" \
    WISPR_FLOW_INSTALL_ROOT="$smoke_root" \
      "$support_dir/bin/wispr-flow" --status
  )"
  grep -qF 'Electron principal: 0' <<< "$smoke_output"
  grep -qF 'Helper: 0' <<< "$smoke_output"
}

package() {
  local support_dir="$srcdir/whsprflow-arch-${_support_commit}"
  local port_dir="$srcdir/wispr-flow-linux-${_port_commit}"
  local app_dir="$pkgdir/opt/wispr-flow-hyprland/usr/lib/wispr-flow"
  local license_dir="$pkgdir/usr/share/licenses/$pkgname"

  install -d "$pkgdir/opt/wispr-flow-hyprland/usr/lib"
  cp -a --no-preserve=ownership "$srcdir/runtime" "$app_dir"
  chmod 4755 "$app_dir/chrome-sandbox"

  install -Dm755 "$support_dir/bin/wispr-flow" \
    "$support_dir/bin/wispr-flow-configure" -t "$pkgdir/usr/bin"
  install -Dm644 "$srcdir/wispr-flow.desktop" \
    "$pkgdir/usr/share/applications/wispr-flow.desktop"
  install -Dm644 "$srcdir/70-wispr-flow-input.rules" \
    "$pkgdir/usr/lib/udev/rules.d/70-wispr-flow-input.rules"
  install -Dm644 "$app_dir/resources/assets/logos/flow-symbol.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/wispr-flow.svg"

  install -Dm644 "$support_dir/LICENSE" "$license_dir/SUPPORT-0BSD"
  install -Dm644 "$support_dir/assets/UNLICENSE" "$license_dir/HELPER-UNLICENSE"
  install -Dm644 "$port_dir/UNLICENSE" "$license_dir/PORT-UNLICENSE"
  install -Dm644 "$app_dir/LICENSE" "$license_dir/ELECTRON-MIT"
  install -Dm644 "$app_dir/LICENSES.chromium.html" \
    "$license_dir/ELECTRON-THIRD-PARTY.html"
  install -Dm644 "$app_dir/resources/licenses/ONNX-MIT" \
    "$app_dir/resources/licenses/ONNX-THIRD-PARTY" -t "$license_dir"
  install -Dm644 "$app_dir/resources/fasttext/LICENSE-fastText" "$license_dir/FASTTEXT-MIT"
  install -Dm644 "$app_dir/resources/fasttext/NOTICE" "$license_dir/FASTTEXT-NOTICE"
  cat > "$license_dir/WISPR-FLOW-PROPRIETARY-NOTICE" <<'EOF'
The Wispr Flow client is proprietary software and remains subject to Wispr's
terms and policies. This community package and its support code grant no
license to the client. See https://wisprflow.ai/terms-of-service/ before use.
EOF
}
