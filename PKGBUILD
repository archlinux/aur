# Maintainer: Asuka Minato <i at asukaminato dot eu dot org>
pkgname=z-library-electron
pkgver=3.3.3
pkgrel=1
pkgdesc="Your gateway to knowledge and culture. use system electron"
arch=(x86_64)
url="https://articles.sk/"
license=('LicenseRef-unknown')
makedepends=(asar nodejs)
depends=(electron44 bash hicolor-icon-theme openssl-3 zlib glibc libevent libstdc++ libgcc)
source=("https://s3proxy-alp.cdn-zlib.sk/swfs_second_public_files/soft/desktop/Z-Library_${pkgver}_amd64.deb")
sha256sums=('c43b23ed3457844312da1a5d51f7ff26924e69a4716e4d09af416c4c1d379232')
options=(!emptydirs)

package() {
	bsdtar -xf data.tar.* -C $pkgdir

	# The application uses the system Electron, so keep only its resources and
	# drop the bundled runtime. ELF files belong below /usr/lib rather than /opt.
	install -d "$pkgdir/usr/lib"
	mv "$pkgdir/opt/Z-Library/resources" "$pkgdir/usr/lib/z-library"
	rm -rf "$pkgdir/opt"

	local resources="$pkgdir/usr/lib/z-library"
	local appdir="$resources/app"
	local tor_proxy="$resources/proxies/torProxy"
	local xray_proxy="$resources/proxies/xray-proxy"

	# asar extract also copies the native modules from app.asar.unpacked.
	asar extract "$resources/app.asar" "$appdir"
	rm -rf "$resources/app.asar" "$resources/app.asar.unpacked"

	# The production code loads Tor, Xray and zstd.dict from resources. The
	# copies below dist-electron are only used in development, and Windows
	# binaries cannot run in this Linux package.
	rm -rf \
		"$appdir/dist-electron/tor" \
		"$appdir/dist-electron/xray" \
		"$appdir/dist-electron/zstd.dict" \
		"$resources/proxies/utils" \
		"$tor_proxy/configs/pluggable_transports" \
		"$tor_proxy/windows-64" \
		"$xray_proxy/xray/windows-64"
	find "$resources/proxies" -type f \( -name '*.ts' -o -name '*.map' \) -delete

	# torrc_template only configures lyrebird; Conjure and its metadata are not
	# referenced by the application.
	rm -f \
		"$tor_proxy/linux-64/pluggable_transports/conjure-client" \
		"$tor_proxy/linux-64/pluggable_transports/README.CONJURE.md" \
		"$tor_proxy/linux-64/pluggable_transports/pt_config.json"

	# Tor has no RPATH and is only started with the bundled libevent preloaded,
	# so it links against the system OpenSSL 3 and these copies are unused.
	rm -f "$tor_proxy/linux-64/libcrypto.so.3" "$tor_proxy/linux-64/libssl.so.3"

	# With a system Electron, process.resourcesPath points into /usr/lib rather
	# than next to this application. Resolve the Tor and Xray proxies and the
	# zstd dictionary from app.getAppPath() instead.
	local old_resources='dirname = path.join(process.resourcesPath'
	local new_resources='dirname = path.join(app.getAppPath(), ".."'
	[[ $(grep -Fc "$old_resources" "$appdir/dist-electron/main.js") == 3 ]] ||
		{ error "Unable to locate the resource paths"; return 1; }
	sed -i "s|$old_resources|$new_resources|" \
		"$appdir/dist-electron/main.js"

	# The upstream package marks build and renderer dependencies as production
	# dependencies. Keep only packages imported by dist-electron and their
	# installed dependency closure.
	node - "$appdir" <<'EOF'
const fs = require("fs");
const path = require("path");

const appDir = path.resolve(process.argv[2]);
const modulesDir = path.join(appDir, "node_modules");
const electronDir = path.join(appDir, "dist-electron");
const keep = new Set();
// zstd-napi lists its build tooling as dependencies; the prebuilt binding
// does not load them at runtime.
const buildOnly = new Set(["@types/node", "node-addon-api", "prebuild-install"]);
const entryPackages = new Set();

function packageName(specifier) {
  if (specifier.startsWith("@")) {
    return specifier.split("/").slice(0, 2).join("/");
  }
  return specifier.split("/")[0];
}

function scanImports(directory) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    const filename = path.join(directory, entry.name);
    if (entry.isDirectory()) {
      scanImports(filename);
      continue;
    }
    if (!entry.isFile() || !/\.(?:c?js|mjs)$/.test(entry.name)) continue;

    const source = fs.readFileSync(filename, "utf8");
    const patterns = [
      /^import\s+(?:[\s\S]*?\s+from\s+)?["']([^"']+)["'];?/gm,
      /\brequire\s*\(\s*["']([^"']+)["']\s*\)/g,
    ];
    for (const pattern of patterns) {
      for (const match of source.matchAll(pattern)) {
        const specifier = match[1];
        if (
          packageName(specifier) === "electron" ||
          specifier.startsWith("node:") ||
          specifier.startsWith(".") ||
          specifier.startsWith("/")
        ) continue;
        entryPackages.add(packageName(specifier));
      }
    }
  }
}

function resolvePackage(name, fromDirectory) {
  let directory = fromDirectory;
  while (directory.startsWith(appDir)) {
    const candidate = path.resolve(directory, "node_modules", name);
    if (fs.existsSync(path.join(candidate, "package.json"))) return candidate;
    const parent = path.dirname(directory);
    if (parent === directory) break;
    directory = parent;
  }
  return null;
}

function addPackage(name, fromDirectory, optional = false) {
  if (buildOnly.has(name)) return;
  const directory = resolvePackage(name, fromDirectory);
  if (!directory) {
    if (optional) return;
    throw new Error(`Missing runtime dependency ${name} required by ${fromDirectory}`);
  }
  if (keep.has(directory)) return;
  keep.add(directory);

  const manifest = JSON.parse(
    fs.readFileSync(path.join(directory, "package.json"), "utf8"),
  );
  for (const dependency of Object.keys(manifest.dependencies || {})) {
    addPackage(dependency, directory);
  }
  for (const dependency of Object.keys(manifest.optionalDependencies || {})) {
    addPackage(dependency, directory, true);
  }
  for (const dependency of Object.keys(manifest.peerDependencies || {})) {
    addPackage(dependency, directory, true);
  }
}

function listPackages(nodeModules, result) {
  if (!fs.existsSync(nodeModules)) return;
  for (const entry of fs.readdirSync(nodeModules, { withFileTypes: true })) {
    if (!entry.isDirectory() && !entry.isSymbolicLink()) continue;
    const entryPath = path.join(nodeModules, entry.name);
    if (entry.name.startsWith("@")) {
      for (const scoped of fs.readdirSync(entryPath, { withFileTypes: true })) {
        if (!scoped.isDirectory() && !scoped.isSymbolicLink()) continue;
        const packagePath = path.join(entryPath, scoped.name);
        result.push(packagePath);
        listPackages(path.join(packagePath, "node_modules"), result);
      }
    } else {
      result.push(entryPath);
      listPackages(path.join(entryPath, "node_modules"), result);
    }
  }
}

scanImports(electronDir);
for (const dependency of entryPackages) addPackage(dependency, appDir);

const installed = [];
listPackages(modulesDir, installed);
installed.sort((left, right) => right.length - left.length);
for (const directory of installed) {
  if (!keep.has(path.resolve(directory))) {
    fs.rmSync(directory, { recursive: true, force: true });
  }
}

console.log(
  `Kept ${keep.size} runtime packages: ${[...entryPackages].sort().join(", ")}`,
);
EOF

	find "$appdir/node_modules" -type d -empty -delete
	find "$appdir/node_modules" -type f \
		\( -name '*.map' -o -name '*.ts' -o -name '*.md' \) -delete
	find "$appdir/node_modules" -path '*/bin/*' -type f -delete

	ln -sf dist "$appdir/public" # fix an upstream path bug

	printf "#!/bin/sh
exec env ELECTRON_ENABLE_LOGGING=1 electron44 /usr/lib/z-library/app \"\$@\"
" | install -Dm755 /dev/stdin $pkgdir/usr/bin/z-library
	find $pkgdir -name "*.desktop" -print -exec sed -i "s/^Exec=.*/Exec=z-library/g" {} \;

	# Upstream does not publish a license; record that for LicenseRef-unknown.
	printf '%s\n' \
		'Z-Library does not provide license terms for this application.' \
		'All rights are reserved by the copyright holders.' |
		install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# Upstream ships several files as world writable.
	chmod -R go-w "$pkgdir"
}
