# Maintainer: redxherring
# Release bumps (upstream tags every release):
#   1. Set pkgver to the new tag, without its leading v (archive v2.3.0.tar.gz -> 2.3.0)
#   2. Update sha256sums (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -sf)
# (credit to aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=open-webui-desktop-bin for the directions):
pkgname=radiance-inference
pkgver=2.6.0
pkgrel=1
pkgdesc="C++20 LLM inference server for AMD GPUs (primarily gfx1201) with OpenAI-compatible HTTP API (release)"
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
        r4d-selftest-chrono-order.patch
        qwenimageeditplus-format-security.patch)
sha256sums=('c93bd7f37dceb4286575437fecd4b34f09e41662ece7544e76a2d86015d5593c'
            'c903669f221faea09545b70525f780001d73648c66cfc472ac9b23df23956400'
            'f03e9c85f9540527b2d1a756238fb3dd25c1e4718c78b48eb0e0ef8b3313c9e5'
            'b688df0cef638cb046daa901c0d1861441fa9f23a0932a51a816977c0d5e5fd5'
            'fa0eca1c4cb8be25bac75aeef973abf44e333df08c58054f36eaa8de2109e951'
            'cc16e44a4ac9b152833159b24e4a3ac261ad65b486182d31987242d70291d4aa'
            '36a1b884e4460b8297b09eac3367d17c47171f93b9856f2eb4fff47f82183022')
# Upstream builds with -Wall -Wextra only; Arch's makepkg.conf CFLAGS add
# -Werror=format-security, which is fatal on inkling2.cpp's nm.f(names[s]).

# Edit for other hardware: run `offload-arch`.
_hip_archs='gfx1201'

# Patch paths are a/radiance/... so -p1 resolves them against ${srcdir}, not
# against the extracted tree.
prepare() {
  patch -p1 -N -i "${srcdir}/inkling2-format-security.patch"
  patch -p1 -N -i "${srcdir}/r4d-selftest-chrono-order.patch"
  patch -p1 -N -i "${srcdir}/qwenimageeditplus-format-security.patch"
}

build() {
  cd "${srcdir}/radiance"
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DRAD_WITH_HIP=ON \
    -DRAD_GPU_TARGETS="${_hip_archs}" \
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
