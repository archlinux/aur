# Maintainer: Eugene Flanagin <eflanagin@pm.me>
#
# SRS is a Linux system information viewer inspired by SIV64X (System Information Viewer) and
# built to improve on it. SIV is the work of Ray Hinchliffe, RH Software (https://rh-software.com);
# SRS is an independent project, not affiliated with SIV or its author.

pkgname=srs-sysinfo
pkgver=3.0.0
pkgrel=1
pkgdesc="Linux system information viewer inspired by SIV64X (independent, not affiliated with SIV): GTK3 GUI, 558 report items, user guide, CPU and GPU burn-in, benchmarks"
arch=('x86_64')
url="https://github.com/eugenesflanagin-spec/srs-sysinfo"
# SRS itself is GPL-3.0-or-later; GPL-3.0-only = the three files of the GPU service srs-burnerd ported from
# PenguinBurner's daemon (srs_burnerd.c, burnerd_req.c, burnerd_api.c); MIT = the amdgpu_top-derived GPU view and
# IR Remote's parts, 0BSD = the elksmart-comm protocol in IR Blaster, CC-BY-4.0 = the NREL ZIP-code rates and Ember
# CO2 data (see CREDITS.md)
license=('GPL-3.0-or-later' 'GPL-3.0-only' 'MIT' '0BSD' 'CC-BY-4.0')
depends=('bash' 'gtk3' 'glib2' 'glibc' 'pango' 'cairo' 'sqlite' 'hicolor-icon-theme' 'hwdata' 'systemd')
optdepends=(
  'libayatana-appindicator: system tray icon (like the SIV Icon Tray)'
  'libdrm: The Big Top GPU view and DRM info for AMD cards (libdrm_amdgpu / libdrm, loaded at run time)'
  'elksmart-comm-git: udev rule for the IR Blaster page (ELK Smart / OCRUSTAR USB IR dongles; or install the rule from the IR Blaster tab) (AUR)'
  'polkit: srs-root helper for root-only data, and setting up the GPU service srs-burnerd (one pkexec prompt each)'
  'dmidecode: SMBIOS details and serials (via srs-root)'
  'i2c-tools: DIMM SPD decode with decode-dimms, and the opt-in DIMM PMIC voltages (via srs-root)'
  'ryzen_smu-dkms-git: AMD live memory timings, clocks and SoC voltages (Memory Timings; AUR)'
  'acpi_call-dkms: Tools > ACPI method evaluation (for experts)'
  'smartmontools: SMART attributes (via srs-root)'
  'nvme-cli: NVMe SMART log (via srs-root)'
  'pciutils: PCI config space (via srs-root) and srs-sysreport'
  'usbutils: lsusb in srs-sysreport'
  'lm_sensors: sensor labels/compute lines and srs-sysreport'
  'vulkan-tools: Vulkan driver summary'
  'clinfo: OpenCL platforms'
  'mesa-utils: OpenGL/EGL renderer info'
  'iw: Wi-Fi link details'
  'bluez-utils: Bluetooth controllers'
  'wireplumber: PipeWire audio graph'
  'libpulse: pactl audio info'
  'inxi: srs-sysreport section'
  'lshw: srs-sysreport section'
  'hwinfo: srs-sysreport section'
  'zlib: zlib rows of the Everyday Work benchmark (loaded at run time)'
  'zstd: zstd rows of the Everyday Work benchmark (loaded at run time)'
  'lz4: lz4 rows of the Everyday Work benchmark (loaded at run time)'
  'xz: xz rows of the Everyday Work benchmark (loaded at run time)'
  'curl: libcurl for the optional internet speed test of the Network benchmark (loaded at run time); the curl command for Update hardware lists (or wget)'
  "vulkan-icd-loader: the GPU benchmarks (Vulkan loader, loaded at run time; plus your GPU's Vulkan driver)"
  'rocm-hip-runtime: ROCm / HIP back end of GPU Burnin and the GPU Compute comparison (loaded at run time; hipblas for the library rows)'
  'opencl-icd-loader: OpenCL back end of GPU Burnin and the GPU Compute comparison (loaded at run time; plus an OpenCL driver)'
  'clblast: OpenCL matrix library rows of the GPU benchmarks (loaded at run time)'
  'nvidia-utils: CUDA back end of GPU Burnin and the GPU Compute comparison (NVIDIA driver library libcuda), and NVML (libnvidia-ml) for The Big Top and the GPU service on NVIDIA cards (loaded at run time; ZLUDA works instead on AMD for CUDA)'
  'cuda: NVIDIA runtime compiler (libnvrtc) for SRS CUDA kernels, only a fallback since 2.3 (not needed with ZLUDA; may remove ZLUDA); can be installed later from Options'
)
install=srs-sysinfo.install   # removing the package runs "srs-burnerd --remove" if the GPU service was set up (installing never switches it on)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5d04c4930bf4f204541fe7bb9efb1fe508769a22866c95e08eba877c44955bfa')

build() {
  cd "$pkgname-$pkgver"
  make CC=gcc native
}

check() {
  cd "$pkgname-$pkgver"
  make CC=gcc test-power
  if command -v python3 >/dev/null 2>&1; then make check-licence; fi
}

package() {
  cd "$pkgname-$pkgver"
  make CC=gcc DESTDIR="$pkgdir" SYSPREFIX=/usr install-system
  # srs-burnerd (the GPU service) and its units are installed, NOT enabled: only "pkexec /usr/lib/srs/srs-burnerd
  # --setup" switches it on, and its changes stay locked until --setup --accept-agreement=1
  # all man pages, as the Debian and RPM packages ship them: srs-gui(1), sysreport-search(1), srs-sysreport(1),
  # srs-root(1) and srs-burnerd(8), with the version and month stamped as there (packaging/lib-version.sh)
  install -Dm644 -t "$pkgdir/usr/share/man/man1" packaging/man/*.1
  install -Dm644 packaging/man/srs-burnerd.8 "$pkgdir/usr/share/man/man8/srs-burnerd.8"
  . packaging/lib-version.sh
  stamp_man "$pkgver" "$(release_date "$pkgver" CHANGELOG.md)" "$pkgdir"/usr/share/man/man1/*.1 "$pkgdir/usr/share/man/man8/srs-burnerd.8"
  # the MIT and 0BSD notices of the third-party parts are in CREDITS.md
  install -Dm644 CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
}
