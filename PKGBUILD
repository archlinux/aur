# Maintainer: pngdeity <pngdeity@tutanota.com>
_githubname="apple/pkl-lsp"
_pkgname=pkl-lsp

pkgname=$_pkgname
pkgver=0.10.0
pkgrel=2
pkgdesc="Language Server Protocol implementation for Pkl"
arch=('x86_64' 'aarch64')
url="https://github.com/apple/pkl-lsp"
license=('Apache-2.0')
makedepends=('python')
depends=('glibc' 'zlib')

_graalvm_ver=25.6.5.1
_graalvm_dir=graalvm-community-jdk-25i6-25.0.5.1
_JAR="${pkgname}-${pkgver}.jar"
source=(
  "${_JAR}::${url}/releases/download/${pkgver}/${_JAR}"
  "LICENSE.txt::https://raw.githubusercontent.com/${_githubname}/${pkgver}/LICENSE.txt"
  "RunLspAgent.java"
  "merge-lsp4j-metadata.py"
)
source_x86_64=(
  "graalvm-jdk-${_graalvm_ver}-x64.tar.gz::https://github.com/graalvm/graalvm-ce-builds/releases/download/graal-${_graalvm_ver}/${_graalvm_dir}_linux-x64_bin.tar.gz"
)
source_aarch64=(
  "graalvm-jdk-${_graalvm_ver}-arm64.tar.gz::https://github.com/graalvm/graalvm-ce-builds/releases/download/graal-${_graalvm_ver}/${_graalvm_dir}_linux-aarch64_bin.tar.gz"
)
sha512sums=('6f8b7ff802afd569154fc4fe30c5f17d8aab034ef5964a988b7da79eda753d4eedddb2a31203f6df4d48fd30191500f8b2040d7585296bc3482c001bbf574009'
            '98f6b79b778f7b0a15415bd750c3a8a097d650511cb4ec8115188e115c47053fe700f578895c097051c9bc3dfb6197c2b13a15de203273e1a3218884f86e90e8'
            'b2a669ba1b7345fc213e32d75cd47f63ff593fdb3397d4260c4fdfede2a08cc3c98e9345215e344e941659462b1176d9a76575f2e4b0fea564b9a89e1618b1ca'
            'f05f68e26878fd56f3935ffadc42dc2a0c4e5d3c119231eaf83fa262a10fed2f3eab31d073d9ad6b1813db2c70083d43921443bbb77185fd78add53873b5f49a')
sha512sums_x86_64=('2f71b764e5d22ee5a6571ab1ece4a03df0219508b22d4701371fcefae515f829bb31a4d205f49a38c8d38ebc8f4ccc56ed4501d85de430160656872678f99453')
sha512sums_aarch64=('ef2911a5928a5b0d39f91c51beed5c6b551d23acb6c2a20c24b96cd3a9d221d08753474d64e541b1aee6cf99c720cf9540d9c3d051f555e9da8516d6d56137d8')

prepare() {
  mkdir -p "${srcdir}/graalvm-jdk"

  if [[ "${CARCH}" == "x86_64" ]]; then
    bsdtar --strip-components=1 -xzf "graalvm-jdk-${_graalvm_ver}-x64.tar.gz" -C "${srcdir}/graalvm-jdk"
  else
    bsdtar --strip-components=1 -xzf "graalvm-jdk-${_graalvm_ver}-arm64.tar.gz" -C "${srcdir}/graalvm-jdk"
  fi

  if [[ ! -x "${srcdir}/graalvm-jdk/bin/native-image" ]]; then
    echo "::error::native-image not found in GraalVM JDK"
    exit 1
  fi
}

build() {
  export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(date +%s)}"
  export JAVA_HOME="${srcdir}/graalvm-jdk"
  export GRAALVM_HOME="${JAVA_HOME}"
  export PATH="${JAVA_HOME}/bin:${PATH}"
  export _JAVA_OPTIONS="-Xmx2g"
  export JDK_JAVA_OPTIONS=""

  local JAR="${srcdir}/${_JAR}"

  local METADATA_DIR="${srcdir}/agent-metadata"
  local AGENT_JSON="${METADATA_DIR}/reachability-metadata.json"

  mkdir -p "${METADATA_DIR}"

  javac -cp "${JAR}" -d "${srcdir}/agent-classes" "${srcdir}/RunLspAgent.java"

  java \
    "-agentlib:native-image-agent=config-output-dir=${METADATA_DIR}" \
    --enable-native-access=ALL-UNNAMED \
    -cp "${srcdir}/agent-classes:${JAR}" \
    RunLspAgent "$(mktemp -d /tmp/pkl-lsp-agent-XXXXXX)"

  if [[ ! -f "${AGENT_JSON}" ]]; then
    echo "::error::tracing agent produced no ${AGENT_JSON}"
    exit 1
  fi

  python3 "${srcdir}/merge-lsp4j-metadata.py" "${AGENT_JSON}" "${JAR}" "${METADATA_DIR}/merged-reachability-metadata.json" || {
    echo "::error::lsp4j reflection metadata merge failed"
    exit 1
  }

  # native-image only scans META-INF/native-image/<group>/<artifact>/*.json; a
  # file placed as a direct child of META-INF/native-image/ is silently ignored.
  local STAGE_DIR="${srcdir}/jar-metadata"
  mkdir -p "${STAGE_DIR}/META-INF/native-image/${pkgname}/${pkgname}"
  cp "${METADATA_DIR}/merged-reachability-metadata.json" \
    "${STAGE_DIR}/META-INF/native-image/${pkgname}/${pkgname}/reachability-metadata.json"

  jar --file "${JAR}" -u -C "${STAGE_DIR}" "META-INF/native-image/${pkgname}/${pkgname}/reachability-metadata.json"

  # Verify the update actually landed inside the archive. `jar` cannot extract to
  # stdout, `unzip` is not available in a clean chroot, and `jar --extract` exits
  # 0 even when it matches nothing, so the check must be for the file on disk.
  local VERIFY_DIR="${srcdir}/jar-verify"
  rm -rf "${VERIFY_DIR}"
  mkdir -p "${VERIFY_DIR}"
  jar --extract --file "${JAR}" --dir "${VERIFY_DIR}" \
    "META-INF/native-image/${pkgname}/${pkgname}/reachability-metadata.json"

  local VERIFY_JSON="${VERIFY_DIR}/META-INF/native-image/${pkgname}/${pkgname}/reachability-metadata.json"

  if [[ ! -f "${VERIFY_JSON}" ]]; then
    echo "::error::merged reflection metadata was not injected into the JAR"
    exit 1
  fi

  if ! grep -q '"proxy"' "${VERIFY_JSON}"; then
    echo "::error::injected reflection metadata contains no proxy entries"
    exit 1
  fi

  export _JAVA_OPTIONS="-Xmx6g"

  local _arch_flags=()
  # Upstream's linuxExecutableAarch64 task sets PageSize=65536.
  if [[ "${CARCH}" == "aarch64" ]]; then
    _arch_flags+=(-H:PageSize=65536)
  fi

  native-image \
    -J--enable-native-access=ALL-UNNAMED \
    -march=compatibility \
    --enable-url-protocols=https,http \
    --enable-native-access=ALL-UNNAMED \
    -H:+ReportExceptionStackTraces \
    -H:NativeLinkerOption=-Wl,-z,relro,-z,now \
    -H:+UnlockExperimentalVMOptions \
    -H:+StripDebugInfo \
    -H:+ForeignAPISupport \
    -H:+SharedArenaSupport \
    -H:IncludeResources='NATIVE/.*' \
    -H:IncludeResources='org/pkl/.*' \
    -H:IncludeResources='META-INF/services/.*' \
    -H:IncludeResourceBundles=org.pkl.lsp.errorMessages \
    "${_arch_flags[@]}" \
    -H:-UnlockExperimentalVMOptions \
    -R:MaxHeapSize=1g \
    -jar "${JAR}" \
    -o "${pkgname}"
}

check() {
  cd "${srcdir}"

  ./${pkgname} --version | grep -q "^${pkgname} version "
}

package() {
  cd "${srcdir}"

  install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "${srcdir}/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
