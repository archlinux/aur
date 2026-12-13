# Maintainer: dikkun <dikkun.dev@gmail.com>
#
# license=LicenseRef-Kodak-Alaris-EULA: the vendor EULA (installed as $pkgname/LICENSE) forbids reverse
# engineering and redistribution. No -bin suffix: ArchWiki non-free guidelines reserve
# it for redistributable prebuilt software, and this package ships nothing patched —
# the path/exec-stack fixes below exist only inside the build. The 54 MB upstream
# tarball stays on assets.kodakalaris.com.
#
# The vendor tree is installed at /usr/lib/kodak/kds_e1000, with /opt/kodak as a symlink:
# the binaries hardcode the 10-byte prefix /opt/kodak and the path fixes below keep the byte
# length, so the tree cannot move to /usr/lib/kodak directly. The symlink keeps every ELF
# inside a namcap-valid directory.
pkgname=kodak-alaris-e1000
pkgver=4.2.1
pkgrel=2
pkgdesc='Driver and SANE backend for Kodak Alaris E1000 series scanners (E1025, E1030, E1035, E1040)'
arch=('x86_64')
url='https://www.kodakalaris.com/en/products/e1035-scanner'
license=('LicenseRef-Kodak-Alaris-EULA')
depends=('sane')
makedepends=('patchelf' 'libarchive' 'python')
provides=('libudev0')
conflicts=('libudev0-shim')
backup=('etc/sane.d/kds_e1000.conf')
options=('!strip')
_file=LinuxSoftware_E1000_v$pkgver.x86_64.deb.tar.gz
source=("$_file::https://assets.kodakalaris.com/docimaging/drivers/E1000_Drivers/$_file")
sha256sums=('4f642e88a4279424b7bc843cdcbb9bae794090d52d2c9622ff6b18a8406e88fb')

prepare() {
  cd "$srcdir"
  bsdtar xf "$_file"

  # Flatbed accessory deb (kodak_alarisfb) is out of scope; libopenusb_1.1.0 is superseded.
  local deb
  for deb in kodak_E1000-*.deb; do _unpack_deb kodak "$deb"; done
  _unpack_deb twaindsm twaindsm.deb
  for deb in libopenusb_1.1.16-*.deb; do _unpack_deb openusb "$deb"; done
  for deb in libudev0_*.deb; do _unpack_deb libudev0 "$deb"; done

  _rewrite_vendor_paths
  _clear_execstack
  # The OpenUSB backend keeps an RPATH into its own build tree, which never exists here.
  patchelf --remove-rpath vendor/openusb/usr/local/lib/openusb_backend/linux.so
}

_unpack_deb() {
  local tag=$1 deb=$2
  install -d "vendor/$tag"
  bsdtar xf "$deb" -C "vendor/$tag"
  bsdtar xf "vendor/$tag"/data.tar.* -C "vendor/$tag"
  rm -f "$deb" "vendor/$tag"/{data,control}.tar.* "vendor/$tag"/debian-binary
}

# The vendor hardcodes /usr/local/lib{,64}/. Only that prefix is rewritten, padded
# with extra slashes (/usr/lib///////, still a valid path) to keep the byte length. The
# string tails stay intact: the linker shares them with shorter literals such as ".so",
# so NUL padding at the end would corrupt those (the DS then dlopens ".../lib/driver").
_rewrite_vendor_paths() {
  python3 - "$srcdir/vendor" <<'PY'
import pathlib, sys

root = pathlib.Path(sys.argv[1])
pairs = [
    (b"/usr/local/lib64/", b"/usr/lib/////////"),
    (b"/usr/local/lib/", b"/usr/lib///////"),
]
assert all(len(old) == len(new) for old, new in pairs)

backend_hits = 0
for path in sorted(root.rglob("*")):
    if path.is_symlink() or not path.is_file():
        continue
    data = path.read_bytes()
    if data[:4] != b"\x7fELF":
        continue
    hits = 0
    for old, new in pairs:
        count = data.count(old)
        if count:
            data = data.replace(old, new)
            hits += count
    if hits:
        path.write_bytes(data)
        print(f"{path}: {hits}")
        if path.name.startswith("libsane-kds_e1000.so"):
            backend_hits += hits

if not backend_hits:
    sys.exit("no vendor /usr/local path found in the SANE backend")

# A new vendor release may add a /usr/local path the prefixes above miss; fail the build.
for path in sorted(root.rglob("*")):
    if not path.is_symlink() and path.is_file():
        data = path.read_bytes()
        if data[:4] == b"\x7fELF" and b"/usr/local/" in data:
            sys.exit(f"{path}: /usr/local/ path left after rewrite")

# The TWAIN DSM builds its data-source directory from three movabs immediates, so no
# plain string exists to rewrite. Same-length in-place: "/usr/loc"+"al/lib/t"+"wain"
# is reassembled as "/usr/lib"+"/twain". Fails loudly if the code shape changes.
dsm = root / "twaindsm/usr/local/lib/libtwaindsm.so.2.4.2"
old = (b"\x48\xbe/usr/loc\x48\xb9al/lib/t\x48\x89\x74\x24\x30\x48\x89\x4c\x24\x38"
       b"\xc7\x44\x24\x40wain\xc6\x44\x24\x44\x00")
new = (b"\x48\xbe/usr/lib\x48\xb9/twain\x00\x00\x48\x89\x74\x24\x30\x48\x89\x4c\x24\x38"
       b"\xc7\x44\x24\x40\x00\x00\x00\x00\xc6\x44\x24\x44\x00")
data = dsm.read_bytes()
if data.count(old) != 1:
    sys.exit(f"unexpected libtwaindsm code shape in {dsm}")
dsm.write_bytes(data.replace(old, new))
print(f"{dsm}: twain dir -> /usr/lib/twain")
PY
}

# hippo.so, libuic_io.so and libuic_jpeg.so carry an executable stack; current glibc
# refuses to dlopen them until the PT_GNU_STACK X bit is cleared.
_clear_execstack() {
  local file flags
  while IFS= read -r -d '' file; do
    flags=$(readelf -lW "$file" 2>/dev/null | awk '/GNU_STACK/ {print $(NF-1); exit}')
    [[ $flags == *E* ]] || continue
    patchelf --clear-execstack "$file"
    echo "cleared exec stack: ${file#"$srcdir"/}"
  done < <(find "$srcdir/vendor/kodak/opt" "$srcdir/vendor/kodak/usr/lib/sane" -type f -print0)
}

package() {
  cd "$srcdir/vendor"

  install -d "$pkgdir/usr/lib/kodak"
  cp -a kodak/opt/kodak/kds_e1000 "$pkgdir/usr/lib/kodak/"
  # Windows TWAIN GUI and the dpkg-based uninstaller are out of scope (see Exclusions).
  rm -rf "$pkgdir/usr/lib/kodak/kds_e1000/lib/twaingui" \
         "$pkgdir/usr/lib/kodak/kds_e1000/lib/twaingui.exe" \
         "$pkgdir/usr/lib/kodak/kds_e1000/install"
  # The vendor binaries hardcode /opt/kodak; keep that prefix resolving.
  install -d "$pkgdir/opt"
  ln -s /usr/lib/kodak "$pkgdir/opt/kodak"

  install -Dm755 kodak/usr/local/bin/deviceprobe_E1000 "$pkgdir/usr/bin/deviceprobe_E1000"
  install -Dm644 kodak/etc/sane.d/kds_e1000.conf "$pkgdir/etc/sane.d/kds_e1000.conf"
  install -Dm644 kodak/opt/kodak/kds_e1000/lib/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 kodak/usr/local/lib/twain/kodak/kds_e1000/kds.ds \
    "$pkgdir/usr/lib/twain/kodak/kds_e1000/kds.ds"

  local backend major
  for backend in kodak/usr/lib/sane/libsane-kds_e1000.so.*; do
    backend=${backend##*/}
    major=${backend#*.so.} major=${major%%.*}
    install -Dm755 "kodak/usr/lib/sane/$backend" "$pkgdir/usr/lib/sane/$backend"
    ln -s "$backend" "$pkgdir/usr/lib/sane/${backend%%.so.*}.so.$major"
  done

  cp -a twaindsm/usr/local/lib/libtwaindsm.so* "$pkgdir/usr/lib/"
  cp -a openusb/usr/local/lib/libopenusb.so* "$pkgdir/usr/lib/"
  install -Dm755 openusb/usr/local/lib/openusb_backend/linux.so \
    "$pkgdir/usr/lib/openusb_backend/linux.so"

  install -Dm755 libudev0/lib/x86_64-linux-gnu/libudev.so.0.13.0 "$pkgdir/usr/lib/libudev.so.0.13.0"
  ln -s libudev.so.0.13.0 "$pkgdir/usr/lib/libudev.so.0"

  # SANE autoloads /etc/sane.d/dll.d/*; the vendor installer wrote the same file.
  install -Dm644 /dev/stdin "$pkgdir/etc/sane.d/dll.d/kds_e1000" <<<'kds_e1000'
  # VID-wide so E1025/E1030/E1035/E1040 PIDs need no guessing (vendor listed 1027/1028).
  # Device node only, on add only: otherwise pnphelper runs per interface and on unplug.
  install -Dm644 /dev/stdin "$pkgdir/usr/lib/udev/rules.d/55-kodakdi.rules" \
    <<<'ACTION=="add", SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTR{idVendor}=="29cc", MODE="0666", RUN+="/usr/lib/kodak/kds_e1000/pnphelper action:add"'
  # Debug logs and replay images land here (see /etc/sane.d/kds_e1000.conf); the backend
  # writes its log on open and misbehaves when the directory is absent. Sticky (1777) and
  # root-created: root processes (udev's pnphelper, sudo scanimage) write fixed log names
  # here, and only sticky dirs get the kernel's symlink protection.
  install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf" <<'EOF'
d /var/kodak/common 1777 root root -
d /var/kodak/common/kascannerservice 1777 root root -
d /var/kodak/common/kascannerservice/filters 1777 root root -
d /var/kodak/kds_e1000 1777 root root -
d /var/kodak/kds_e1000/common 1777 root root -
d /var/kodak/kds_e1000/data 1777 root root -
d /var/kodak/kds_e1000/device 1777 root root -
d /var/kodak/kds_e1000/devicemanager 1777 root root -
d /var/kodak/kds_e1000/driver 1777 root root -
d /var/kodak/kds_e1000/driverlexexe 1777 root root -
d /var/kodak/kds_e1000/hippo 1777 root root -
d /var/kodak/kds_e1000/pnphelper 1777 root root -
d /var/kodak/kds_e1000/profiles 1777 root root -
d /var/kodak/kds_e1000/sanetwain 1777 root root -
d /var/kodak/kds_e1000/twain 1777 root root -
d /var/kodak/kds_e1000/userfiles 1777 root root -
EOF
}
