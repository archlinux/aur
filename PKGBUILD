# Maintainer: Ludovic Lerus <little.corn3620@fastmail.com>
pkgname=hubble.md
pkgver=0.4.1
pkgrel=2
pkgdesc="Local-first Markdown editor (Hubble desktop app)"
arch=('x86_64' 'aarch64')
url="https://hubble.md"
license=('MIT')
depends=('electron42' 'libsecret' 'bash')
optdepends=('org.freedesktop.secrets: keyring for Chat sign-in (gnome-keyring, keepassxc or kwallet)')
makedepends=('pnpm' 'nodejs' 'npm' 'git')
provides=("hubble-md=$pkgver")
conflicts=('hubble.md-bin')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/bholmesdev/hubble.md/archive/refs/tags/desktop-v$pkgver.tar.gz")
sha256sums=('2d4397cff053ac3b379a5e4efff5bc294a370d4f1162ed1a0a71c1647def2edf')

_pkgsrc="hubble.md-desktop-v$pkgver"

# Packages the main process loads from node_modules at runtime; everything else
# it imports is bundled into out/main. @hubble.md/chat stays external: it pulls
# in the openai SDK, whose source holds an `import ... from` string that makes
# electron-vite inject its __dirname shim inside a string literal (app then
# fails with "__dirname is not defined"). See MAINTAINER.md.
_runtime_deps=('electron-updater' 'ignore' 'zod' '@hubble.md/chat')

prepare() {
	cd "$srcdir/$_pkgsrc"

	# Upstream externalizes every desktop dependency from the main bundle and
	# ships the full node_modules. We ship only _runtime_deps, so bundle all the
	# other ones (workspace packages like @hubble.md/commands, keymatch, ...).
	node -e 'const fs=require("fs");
		const keep=new Set(process.argv.slice(1));
		const exclude=Object.keys(require("./apps/desktop/package.json").dependencies)
			.filter(d=>!keep.has(d));
		const f="apps/desktop/electron.vite.config.ts";
		const s=fs.readFileSync(f,"utf8");
		const re=/(main:\s*\{\s*plugins:\s*\[\s*externalizeDepsPlugin\(\{\s*exclude:\s*)\[[^\]]*\]/;
		if(!re.test(s)) throw new Error("main externalizeDepsPlugin({exclude}) not found in "+f);
		fs.writeFileSync(f,s.replace(re,(_,head)=>head+JSON.stringify(exclude)));' \
		"${_runtime_deps[@]}"

	# Bundled agent skills live in Resources/skills in upstream's packages; with
	# the system Electron, process.resourcesPath is Electron's own dir, so read
	# them from out/skills, which we ship.
	node -e 'const fs=require("fs");
		const f="apps/desktop/electron/main.ts";
		const from="path.join(process.resourcesPath, \"skills\")";
		const s=fs.readFileSync(f,"utf8");
		if(!s.includes(from)) throw new Error(from+" not found in "+f);
		fs.writeFileSync(f,s.replace(from,"fileURLToPath(new URL(\"../skills\", import.meta.url))"));'

	# Tailwind v4 scans the git tree for utility classes; the tarball has no
	# .git, so without this the app builds unstyled. See MAINTAINER.md.
	git init -q
	git add -A
}

build() {
	cd "$srcdir/$_pkgsrc"

	export ELECTRON_SKIP_BINARY_DOWNLOAD=1
	export PUPPETEER_SKIP_DOWNLOAD=1
	export HUSKY=0
	export CI=true

	pnpm install --frozen-lockfile
	pnpm --filter "@hubble.md/desktop..." build

	# Minimal runtime node_modules: _runtime_deps at the range the desktop app
	# declares. Workspace packages are copied in as built (package.json + dist)
	# and their own deps are installed alongside.
	local rt="$srcdir/runtime"
	rm -rf "$rt"
	install -d "$rt"
	node -e 'const fs=require("fs");
		const desktop=require("./apps/desktop/package.json").dependencies;
		const ws=Object.fromEntries(fs.readdirSync("packages")
			.map(d=>"packages/"+d).filter(d=>fs.existsSync(d+"/package.json"))
			.map(d=>[JSON.parse(fs.readFileSync(d+"/package.json","utf8")).name,d]));
		const deps={}, local=[];
		for(const k of process.argv.slice(2)){
			if(ws[k]){
				local.push(ws[k]);
				for(const [d,v] of Object.entries(require("./"+ws[k]+"/package.json").dependencies||{})){
					if(v.startsWith("workspace:")) throw new Error(k+" needs workspace package "+d);
					deps[d]??=v;
				}
			}else if(desktop[k]) deps[k]=desktop[k];
			else throw new Error("desktop app does not depend on "+k);
		}
		fs.writeFileSync(process.argv[1]+"/package.json",
			JSON.stringify({name:"hubble-md-runtime",version:"0.0.0",private:true,dependencies:deps}));
		fs.writeFileSync(process.argv[1]+"/workspace-packages",local.join("\n")+"\n");' \
		"$rt" "${_runtime_deps[@]}"
	npm install --omit=dev --no-audit --no-fund --prefix "$rt"

	local dir name
	while read -r dir; do
		[[ -n $dir ]] || continue
		name=$(node -p 'require(process.argv[1]).name' "$PWD/$dir/package.json")
		install -d "$rt/node_modules/$name"
		cp "$dir/package.json" "$rt/node_modules/$name/"
		cp -r "$dir/dist" "$rt/node_modules/$name/dist"
	done < "$rt/workspace-packages"
}

package() {
	cd "$srcdir/$_pkgsrc"

	local appdir="$pkgdir/usr/lib/$pkgname"
	install -d "$appdir"
	cp -r apps/desktop/out "$appdir/out"
	cp -r "$srcdir/runtime/node_modules" "$appdir/node_modules"

	printf '{\n  "name": "hubble-md",\n  "productName": "Hubble",\n  "version": "%s",\n  "type": "module",\n  "main": "./out/main/main.js"\n}\n' \
		"$pkgver" > "$appdir/package.json"

	# Launcher: see MAINTAINER.md (keyring).
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<'EOF'
#!/bin/bash
# Hubble launcher. See MAINTAINER.md in the packaging repo.

# Extra Electron/Chromium flags, one per line, # starts a comment line.
flags=()
flags_file="${XDG_CONFIG_HOME:-$HOME/.config}/hubble.md-flags.conf"
if [[ -r $flags_file ]]; then
	while IFS= read -r line || [[ -n $line ]]; do
		line="${line#"${line%%[![:space:]]*}"}"
		line="${line%"${line##*[![:space:]]}"}"
		[[ -z $line || $line == \#* ]] && continue
		flags+=("$line")
	done < "$flags_file"
fi

# Chat sign-in needs Electron's safeStorage backed by a real keyring. Chromium
# picks one only on desktops it recognizes (GNOME, KDE, Xfce, ...) and falls
# back to plaintext elsewhere (Hyprland, Sway, niri, ...), which Hubble refuses.
# There, default to the freedesktop Secret Service (gnome-keyring, KWallet's
# ksecretd, KeePassXC) unless the user picked a --password-store.
store=--password-store=gnome-libsecret
[[ ${XDG_CURRENT_DESKTOP:-} == *KDE* ]] && store=
for arg in "${flags[@]}" "$@"; do
	[[ $arg == --password-store* ]] && store=
done
# Flags Arch's electron42 wrapper adds from its own config count too.
conf="${XDG_CONFIG_HOME:-$HOME/.config}"
if grep -qs -- '^[[:space:]]*--password-store' \
	"$conf/electron42-flags.conf" "$conf/electron-flags.conf"; then
	store=
fi
exec electron42 /usr/lib/hubble.md "${flags[@]}" ${store:+"$store"} "$@"
EOF

	install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$pkgname.desktop" <<-EOF
		[Desktop Entry]
		Type=Application
		Name=Hubble
		GenericName=Markdown Editor
		Comment=Local-first Markdown editor
		Exec=$pkgname %U
		Icon=$pkgname
		Terminal=false
		Categories=Office;Utility;TextEditor;
		MimeType=text/markdown;text/x-markdown;
		StartupWMClass=Hubble
		StartupNotify=true
	EOF

	install -Dm644 apps/desktop/assets/icon.png \
		"$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
	install -Dm644 apps/desktop/assets/icon-master-1024.png \
		"$pkgdir/usr/share/icons/hicolor/1024x1024/apps/$pkgname.png"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
