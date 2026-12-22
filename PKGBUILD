# Maintainer: redxherring
# Release bumps (upstream tags every release):
#   1. Set pkgver to the new tag, without its leading v (archive v2.3.0.tar.gz -> 2.3.0)
#   2. Update sha256sums (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -Csf). -C is not optional taste: 2.8.0 moved
#      core/server/*.cpp to core/server/adapters/, and a reused src/ keeps both
#      copies, which core/CMakeLists.txt's CONFIGURE_DEPENDS globs then archive twice.
# (credit to aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=open-webui-desktop-bin for the directions):
pkgname=radiance-inference
pkgver=2.12.0
pkgrel=1
pkgdesc="C++20 LLM inference server for AMD GPUs (built for the newest detected GPU) with OpenAI-compatible HTTP API (release)"
arch=('x86_64')
url="https://codeberg.org/StillDeadcode/radiance"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'ffmpeg' 'rocm-hip-runtime' 'openblas')
makedepends=('cmake' 'ninja' 'openblas' 'rocm-hip-sdk')
optdepends=('curl: hfget.sh model-download helper (/usr/libexec/radiance/hfget.sh)'
            'jq: hfget.sh'
            'python3: rad-export tool (/usr/bin/rad-export)')
# Same files as the live-HEAD build of this project; only one may be installed.
conflicts=('radiance-inference-git')
backup=('etc/radiance/radiance.yaml'
        'etc/radiance/radiance.env')
install=${pkgname}.install
options=('!lto' '!debug')
# Codeberg serves the tag snapshot; it extracts to ${srcdir}/radiance. No submodules
# and no FetchContent/file(DOWNLOAD) in CMakeLists.txt, so this build is the git build.
source=("https://codeberg.org/StillDeadcode/radiance/archive/v${pkgver}.tar.gz"
        radiance.service
        radiance.yaml
        radiance.env
        inkling2-format-security.patch
        qwenimageeditplus-format-security.patch
        pr-1571-minimaxh3-buffer-liveness.patch
        pr-1577-hip-kernel-arg-padding.patch
        pr-1589-glm-router-scope.patch
        pr-1596-rowtopk-shortlist-ids.patch
        pr-1597-muse-spaced-ascii-header.patch
        pr-1599-kandinsky6sr-multiwindow.patch)
sha256sums=('5fa84849d00f33098247e2f1b1edef4902e17a26856b9a0765fde7b6bcbd0d65'
            'c903669f221faea09545b70525f780001d73648c66cfc472ac9b23df23956400'
            '3fcfb390e9ca44a0054fbd15f1461094f2a8486f3dd27140815bd1c13778a11b'
            'b688df0cef638cb046daa901c0d1861441fa9f23a0932a51a816977c0d5e5fd5'
            'fa0eca1c4cb8be25bac75aeef973abf44e333df08c58054f36eaa8de2109e951'
            '36a1b884e4460b8297b09eac3367d17c47171f93b9856f2eb4fff47f82183022'
            '43412630ca2a34bdfc2463466654e03ac0b11f99761cddca497f715f24511715'
            'b39885c0a7bcecbff977d4763fcaa906d3b1d0b526d28a0e5ff5ce960f32cc81'
            'f44a263fcad37ecfe3c3e15f1261b74e7c0166368d7fb00e8ec0bad39a26f992'
            '18dd636311e8fce03a26ccc21e059cdcc1e339ce158cda313dc533c55b0f4a70'
            '2cce0b56fb341ec55b6e8f2cba95420f4145b3de59b26a4a891a5e5627cce005'
            'cc8be0c047d7f85474035d2cd55f4652d81baf2427aadf5ea424dd4dcc9ffd84')
# Upstream builds with -Wall -Wextra only; Arch's makepkg.conf CFLAGS add
# -Werror=format-security, which is fatal on inkling2.cpp's nm.f(names[s]).

# Device kernels are compiled for the architectures detected here, at build time, so
# one package adapts to the machine building it. Ladder: RAD_GPU_TARGETS (verbatim
# override) -> the ROCm arch tool, which is what upstream's own fallback runs -> the
# KFD topology. Detection picks ONE architecture: the newest one. The newest card is
# the inference GPU; the others are usually display adapters, and compiling kernels
# for them only lengthens the build. A multi-arch inference box names every card
# verbatim: RAD_GPU_TARGETS='gfx1201;gfx1100'. An empty -DRAD_GPU_TARGETS is "defined
# but empty", which upstream reads as "skip detection" (CMakeLists.txt:50): the HIP
# backend stays ON with an empty target list and the libraries print STATUS
# "no GPU targets".
_detect_gpu_targets() {
  local out='' a f v tool

  # 1. The override wins verbatim, whole list and all. Set-but-blank is a typo, not a
  #    request for a device-kernel-less build, so it fails closed instead of falling
  #    through.
  if [[ -n ${RAD_GPU_TARGETS+x} ]]; then
    [[ -n ${RAD_GPU_TARGETS//[[:space:]]/} ]] || {
      echo "radiance-inference: RAD_GPU_TARGETS is set but empty - name at least one arch (e.g. 'gfx1201;gfx1100') or unset it to detect." >&2
      return 1
    }
    printf '%s\n' "$RAD_GPU_TARGETS"
    return 0
  fi

  # 2. One line per visible device, integrated graphics included; keep gfx* only
  #    (amdgpu-arch is the older name of the same tool).
  for tool in offload-arch amdgpu-arch; do
    command -v "$tool" >/dev/null 2>&1 || continue
    for a in $("$tool" 2>/dev/null); do
      [[ $a == gfx* ]] || continue
      [[ ";${out};" == *";${a};"* ]] || out="${out:+${out};}${a}"
    done
    [[ -n $out ]] && break
  done

  # 3. No tool on PATH, or it enumerated no card: read the cards straight off KFD.
  #    gfx_target_version is decoded as upstream does (core/diag/sysinfo.cpp):
  #    gfx<major><minor hex><step hex>, so 120001 -> gfx1201 and 110501 -> gfx1151.
  if [[ -z $out ]]; then
    for f in /sys/class/kfd/kfd/topology/nodes/*/properties; do
      [[ -r $f ]] || continue
      v=$(grep -E '^gfx_target_version [0-9]+$' "$f" | head -1 | sed -E 's/^gfx_target_version //')
      [[ -n $v ]] || continue
      v=$((10#$v))
      ((v > 0)) || continue   # 0: a CPU node
      a=$(printf 'gfx%d%x%x' $((v / 10000)) $(((v / 100) % 100)) $((v % 100)))
      [[ ";${out};" == *";${a};"* ]] || out="${out:+${out};}${a}"
    done
  fi

  [[ -n $out ]] || {
    echo "radiance-inference: cannot detect GPU targets - set RAD_GPU_TARGETS (e.g. 'gfx1201;gfx1100') or install ROCm." >&2
    return 1
  }

  # Newest arch only: version sort puts the highest gfx number last (gfx90a < gfx1100
  # < gfx1201), so the other cards' arch drops out of the build.
  printf '%s\n' "${out//;/$'\n'}" | sort -V | tail -1
}

# Patch paths are a/radiance/... so -p1 resolves them against ${srcdir}, not
# against the extracted tree.
prepare() {
  patch -p1 -N -i "${srcdir}/inkling2-format-security.patch"
  patch -p1 -N -i "${srcdir}/qwenimageeditplus-format-security.patch"
  patch -p1 -N -i "${srcdir}/pr-1571-minimaxh3-buffer-liveness.patch"
  patch -p1 -N -i "${srcdir}/pr-1577-hip-kernel-arg-padding.patch"
  patch -p1 -N -i "${srcdir}/pr-1589-glm-router-scope.patch"
  patch -p1 -N -i "${srcdir}/pr-1596-rowtopk-shortlist-ids.patch"
  patch -p1 -N -i "${srcdir}/pr-1597-muse-spaced-ascii-header.patch"
  patch -p1 -N -i "${srcdir}/pr-1599-kandinsky6sr-multiwindow.patch"
}

build() {
  cd "${srcdir}/radiance"
  # Always an explicit, non-empty list (see _detect_gpu_targets); RAD_WITH_HIP=ON stays
  # so a machine with no detectable GPU fails here rather than shipping host-only.
  local targets
  targets=$(_detect_gpu_targets) || return 1
  msg "radiance-inference: HIP device kernels for ${targets}"
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DRAD_WITH_HIP=ON \
    -DRAD_GPU_TARGETS="${targets}" \
    -DRAD_WITH_FFMPEG=ON \
    -DRAD_BUILD_TESTS=OFF \
    -DRAD_HIP_VOPD_REPEATABLE=OFF
  cmake --build build --parallel
}

package() {
  cd "${srcdir}/radiance"
  DESTDIR="${pkgdir}" cmake --install build
  # upstream install rules miss data/recipes/*.recipe (Dockerfile lines 204-205 replicate this)
  install -d "${pkgdir}/usr/share/radiance/recipes"
  install -m644 data/recipes/*.recipe -t "${pkgdir}/usr/share/radiance/recipes/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"

  install -Dm644 "${srcdir}/radiance.service" "${pkgdir}/usr/lib/systemd/system/radiance.service"
  # 2.0.0: the server reads all settings from radiance.yaml (CLI flags are refused).
  # The YAML ships 0644 - with server.api-key-env it carries no secret - and the
  # directory ships 0755 so local users can actually read it. radiance.env is the
  # single 0600 EnvironmentFile: the API key plus the optional engine knobs, so it
  # ships root-only: 0644 would leak the key to every local user. The unit has no
  # User= and PID 1 reads EnvironmentFile as root, so 0600 costs nothing; the env
  # file's protection comes from its own mode, not from the directory.
  install -d -m755 "${pkgdir}/etc/radiance"
  install -Dm644 "${srcdir}/radiance.yaml"    "${pkgdir}/etc/radiance/radiance.yaml"
  install -Dm600 "${srcdir}/radiance.env"     "${pkgdir}/etc/radiance/radiance.env"
  # /srv/models/rad: our server.download-dir and upstream's model dir (README:77).
  # ReadWritePaths= needs it to exist (it does not create paths); hfget.sh mkdir -p's
  # below it. The service runs as root (no User=), so root:root; 0755 - published
  # weights are public and UMask=0077 makes fetched files root-only anyway.
  install -d -m755 "${pkgdir}/srv/models/rad"
}
