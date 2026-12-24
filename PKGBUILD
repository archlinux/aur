# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>

pkgbase=catwalk3d
pkgname=(catwalk3d catwalk3d-thumbnailer)
pkgver=2.5.2
pkgrel=1
_stepio_ver=0.3.0
_meshalgo_ver=0.4.0
_geometry_ver=0.5.0
pkgdesc="Headless 3D model thumbnails rendered on the CPU, entirely in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/cmeister2/catwalk3d"
license=('MIT')
makedepends=('cargo')
# makepkg's -flto turns the bundled zstd C objects into GCC bitcode that the
# Rust linker cannot resolve. Cargo still applies the crate's own thin LTO.
# Full debuginfo on the large generated CAD crates pushes rustc past 7 GB per
# job and gets parallel builds OOM-killed.
options=('!lto' '!debug')
# The crates.io tarball ships the Cargo.lock matching the upstream release.
source=("$pkgbase-$pkgver.tar.gz::https://static.crates.io/crates/$pkgbase/$pkgbase-$pkgver.crate"
        "truck-stepio-$_stepio_ver.tar.gz::https://static.crates.io/crates/truck-stepio/truck-stepio-$_stepio_ver.crate"
        "truck-stepio-$_stepio_ver-fixes.patch"
        "truck-meshalgo-$_meshalgo_ver.tar.gz::https://static.crates.io/crates/truck-meshalgo/truck-meshalgo-$_meshalgo_ver.crate"
        "truck-meshalgo-$_meshalgo_ver-fixes.patch"
        "truck-geometry-$_geometry_ver.tar.gz::https://static.crates.io/crates/truck-geometry/truck-geometry-$_geometry_ver.crate"
        "truck-geometry-$_geometry_ver-fixes.patch"
        "catwalk3d-$pkgver-step-normals.patch"
        "catwalk3d-$pkgver-step-voids.patch"
        "catwalk3d-$pkgver-step-slivers.patch"
        "catwalk3d.thumbnailer")
sha256sums=('28059a8243b70fe122042bdd3977f189af48696747e1a0670c9e3c42a74aa1ca'
            '2d29cf5b0dec4b927e80b5dca26ce3ca69601c77ea5b9c953e30bfc3e123d189'
            'f20e45218a6d26051a8b1159d419079fe58c8cb0bda093fdcea450d47f9bb945'
            'e18f325738e822c79bb1a48897ec789cbf50cbeeb0841105295f9da85bdf3613'
            '03a43ef1d6e6fee92574976b93bcacb2cda89e65735eb24390d08198d17da814'
            '4d9d85f203fdbc2d206a38b8e7c4417a05a2eb589be8b81ecfe9f98faafc425d'
            '983c6cf4dd7bfeb0b3e34c071e4b324623574a50480215e3f1af7e50cac98a22'
            '0773197956842f7ddfa0794658cecae69d79f2a9e99ce55b47718bd3908f1427'
            '61a983579b8de187b94f59d9827eb13312897ec72d40d5b507d035deaa7fb3a0'
            '42b7bbaf5801a7c9e8089657ea51b9311a8ce260fc9374f03b63c6885a828c77'
            '403cad6fce8f423736b0db2fc9688bae96c7946fdddb344543e2f91b20696339')

prepare() {
  # STEP import fixes for truck-stepio 0.3.0, still the latest release:
  # - B-splines with unclamped knot vectors (periodic curves exported by Open
  #   CASCADE, uniform curves and surfaces) are restricted to their STEP domain
  #   instead of evaluating to NaN past it, which made catwalk reject the file
  #   with "STEP geometry contains non-finite points";
  # - PARABOLA edges are no longer read as hyperbolas (upstream 347c18d);
  # - edges of a SURFACE_CURVE follow its 3D curve rather than its pcurve, which
  #   Open CASCADE marks as master: trimming the pcurve by projecting the
  #   vertices mixed up u = 0 and 2π on cylinders, so a half circle ending on
  #   the seam covered the other half, leaving faces empty or filled in;
  # - a B-spline edge curve is cut at the edge's vertices when the edge only
  #   uses part of it (a chamfer edge on a line drawn 140 mm long), instead of
  #   meshing its face along the whole curve into long spikes.
  patch -d "truck-stepio-$_stepio_ver" -p1 < "truck-stepio-$_stepio_ver-fixes.patch"
  # Tessellation fix for truck-meshalgo 0.4.0, still the latest release: a
  # boundary point whose parameter search converged far outside the domain of a
  # B-spline face is searched again, instead of making the face's adaptive
  # division run for minutes (Open CASCADE fillets). A face that is straight in
  # one direction, such as a cylinder along its axis, gets interior mesh points
  # across its curvature when its boundary alone misses the surface, instead of
  # being drawn as a flat chamfer between its long boundary lines (the rounded
  # side edges of the GameKid P16 cartridge); from github.com/gyscos/truck
  # branch meshalgo-straight-grid.
  patch -d "truck-meshalgo-$_meshalgo_ver" -p1 < "truck-meshalgo-$_meshalgo_ver-fixes.patch"
  # Revolved surfaces (STEP cylinders and cones) are divided around their axis
  # by their radius, not its square root, which made those interior points too
  # coarse above a radius of 1 and too fine below; same branch.
  patch -d "truck-geometry-$_geometry_ver" -p1 < "truck-geometry-$_geometry_ver-fixes.patch"

  cd "$pkgbase-$pkgver"
  # Smooth-shade STEP B-rep faces with the surface normals Truck computes at
  # each mesh vertex, instead of flat triangles: at thumbnail tolerances a
  # fillet is only two or three facets wide and reads as a chamfer.
  patch -p1 < "../catwalk3d-$pkgver-step-normals.patch"
  # Draw solids with sealed cavities (BREP_WITH_VOIDS, written by Open CASCADE)
  # from their outer shell instead of rejecting the file; from
  # github.com/gyscos/catwalk3d branch step-brep-with-voids.
  patch -p1 < "../catwalk3d-$pkgver-step-voids.patch"
  # Leave out a face so narrow that its outline collapses to a line at the
  # thumbnail tolerance: Truck draws it as a unit square at the origin of its
  # plane, away from the model.
  patch -p1 < "../catwalk3d-$pkgver-step-slivers.patch"
  printf '\n[patch.crates-io]\ntruck-stepio = { path = "../truck-stepio-%s" }\ntruck-meshalgo = { path = "../truck-meshalgo-%s" }\ntruck-geometry = { path = "../truck-geometry-%s" }\n' \
    "$_stepio_ver" "$_meshalgo_ver" "$_geometry_ver" >> Cargo.toml
  export RUSTUP_TOOLCHAIN=stable
  # Not --locked: the overrides change the truck-stepio, truck-meshalgo and
  # truck-geometry entries of Cargo.lock, and only those; every other dependency
  # stays at its locked version.
  cargo fetch --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin catwalk
}

check() {
  cd "$pkgbase-$pkgver"
  # The crate omits the upstream test fixtures, so smoke-test the bundled example.
  target/release/catwalk examples/models/gear.obj --output - --size 64 > /dev/null
}

package_catwalk3d() {
  depends=('glibc' 'gcc-libs')

  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/catwalk "$pkgdir/usr/bin/catwalk"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_catwalk3d-thumbnailer() {
  pkgdesc="Desktop thumbnailer for STL, 3MF and STEP models using catwalk3d"
  arch=('any')
  depends=('catwalk3d' 'coreutils' 'util-linux')
  # Both register the same MIME types, so which one runs would be unpredictable.
  conflicts=('stl-thumb')

  install -Dm644 catwalk3d.thumbnailer "$pkgdir/usr/share/thumbnailers/catwalk3d.thumbnailer"
  install -Dm644 "$pkgbase-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
