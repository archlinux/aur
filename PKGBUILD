# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=elecwhat
pkgver=1.16.4
pkgrel=1
pkgdesc='Simple desktop WhatsApp client for Linux'
arch=('x86_64')
url='https://github.com/piec/elecwhat'
license=('GPL-3.0-only')
depends=('electron' 'hicolor-icon-theme' 'libstdc++' 'libvips' 'glib2' 'bash' 'glibc' 'libgcc')
makedepends=('nodejs' 'npm' 'node-gyp' 'pkgconf')
conflicts=('elecwhat-bin')
options=('!debug')
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/piec/elecwhat/archive/refs/tags/v$pkgver.tar.gz"
    # GitHub source archives only contain Git LFS pointer files for the images
    "app-512.png::https://github.com/piec/elecwhat/raw/v$pkgver/static/app-512.png"
    "app.png::https://github.com/piec/elecwhat/raw/v$pkgver/static/app.png"
    "$pkgname"
    "node-addon-api-8.5.0.tgz::https://registry.npmjs.org/node-addon-api/-/node-addon-api-8.5.0.tgz"
)
sha256sums=(
    '1d1285179ba23c14357f973f28ff2ed1a35b5e31a28849df1fd135107b72ce17'
    '72e93aafe32142ca912effb4aafb5609fd5d1a16c02c3c5c1db03b386f9fc8cd'
    'f072239f7e5b3a3dd13ca8d7438b55a98971455dec7107e2b3abce7d23a5255d'
    'a06f6f4fe6213483d7f1971455b1ff4ba7d6e8d26c4e10dc9e22b3a4592789fd'
    'd12f07c8162283b6213551855f1da8dac162331374629830b5e640f130f07910'
)

prepare() {
    cd "$srcdir/$pkgname-$pkgver"
    cp "$srcdir/app-512.png" static/app-512.png
    cp "$srcdir/app.png" static/app.png
}

build() {
    cd "$srcdir/$pkgname-$pkgver"

    # Install production dependencies only, skipping sharp's prebuilt optional
    # @img binaries. The root postinstall wants dev-only
    # patch-package/electron-builder, so install scripts are skipped.
    npm ci --omit=dev --omit=optional --ignore-scripts --no-audit --no-fund --cache "$srcdir/npm-cache"

    # sharp's build needs node-addon-api (a sharp devDependency); node-gyp is
    # provided by the system package.
    mkdir -p node_modules/node-addon-api
    bsdtar -xf "$srcdir/node-addon-api-8.5.0.tgz" -C node_modules/node-addon-api --strip-components=1

    # Build sharp against Arch's hardened libvips instead of using prebuilt
    # binaries.
    SHARP_FORCE_GLOBAL_LIBVIPS=1 \
        node-gyp rebuild --directory=node_modules/sharp/src --nodedir=/usr

    # Stage the compiled addon for package().
    install -Dm755 node_modules/sharp/src/build/Release/sharp-linux-x64.node \
        "$srcdir/sharp-linux-x64.node"

    # Generate the full hicolor icon set like upstream's electron-builder
    # pacman package. KDE requests small icon sizes for its launcher, panel
    # and task manager, so installing only 512x512 can leave it without an
    # icon.
    ICONS_DIR="$srcdir/icons" node --input-type=module -e '
        import { mkdirSync } from "node:fs";
        import path from "node:path";
        import sharp from "sharp";
        const out = process.env.ICONS_DIR;
        for (const size of [16, 24, 32, 48, 64, 128, 256]) {
            mkdirSync(path.join(out, `${size}x${size}`), { recursive: true });
            await sharp("static/app-512.png")
                .resize(size, size)
                .png()
                .toFile(path.join(out, `${size}x${size}`, "elecwhat.png"));
        }
    '
    install -Dm644 "$srcdir/app-512.png" "$srcdir/icons/512x512/elecwhat.png"
}

check() {
    cd "$srcdir/$pkgname-$pkgver"

    node --input-type=module -e '
        import sharp from "sharp";
        const webp = await sharp({
            create: { width: 2, height: 2, channels: 3, background: "#fff" }
        }).webp().toBuffer();
        const png = await sharp(webp).png().toBuffer();
        if (png.subarray(0, 4).toString("hex") !== "89504e47") {
            throw new Error("sharp webp to png conversion failed");
        }
    '
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -d "$pkgdir/usr/lib/$pkgname"
    cp -a package.json LICENSE src src-web static locales node_modules "$pkgdir/usr/lib/$pkgname/"

    # Build-only helper used to compile sharp
    rm -rf "$pkgdir/usr/lib/$pkgname/node_modules/node-addon-api"

    # Replace node-gyp's intermediate build tree with the compiled sharp addon
    rm -rf "$pkgdir/usr/lib/$pkgname/node_modules/sharp/src/build"
    install -Dm755 "$srcdir/sharp-linux-x64.node" \
        "$pkgdir/usr/lib/$pkgname/node_modules/sharp/src/build/Release/sharp-linux-x64.node"

    # Drop unused CLI entry points (they would otherwise imply a runtime
    # dependency on the system nodejs) and leftover empty directories
    find "$pkgdir/usr/lib/$pkgname/node_modules" -type d \( -name bin -o -name .bin \) -prune -exec rm -rf {} +
    find "$pkgdir/usr/lib/$pkgname/node_modules" -depth -type d -empty -delete

    install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"

    for size in 16 24 32 48 64 128 256 512; do
        install -Dm644 "$srcdir/icons/${size}x${size}/elecwhat.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/$pkgname.png"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Keep the desktop entry in sync with upstream's electron-builder config
    install -d "$pkgdir/usr/share/applications"
    node --input-type=module -e '
        import { desktopEntry } from "./src/desktop-entry.mjs";
        process.stdout.write(desktopEntry({ exec: "elecwhat %U", icon: "elecwhat" }));
    ' > "$pkgdir/usr/share/applications/$pkgname.desktop"
    chmod 644 "$pkgdir/usr/share/applications/$pkgname.desktop"
}
