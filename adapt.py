#!/usr/bin/env python3
"""Fit Omarchy's shell to a system it does not own. Usage: adapt.py <omarchy tree>

Every edit checks what it replaces, so an upstream change stops the build."""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])

def edit(name, *pairs):
    path = root / name; text = path.read_text()
    for old, new in pairs:
        if text.count(old) != 1: sys.exit(f"{name}: expected once, found {text.count(old)}: {old!r}")
        text = text.replace(old, new)
    path.write_text(text)

# Menu entries that need Omarchy's packages, boot setup or repositories.
HIDE = """install.ai install.cli install.service install.development install.editor install.gaming install.browser
    install.windows install.preinstalls install.style.font.maple
    remove.ai remove.cli remove.service remove.development remove.gaming remove.browser remove.preinstalls
    remove.factory-reset remove.security.fido2 remove.security.fingerprint
    update.channel update.password setup.region.edition
    setup.security.fido2 setup.security.fingerprint setup.security.passwordless-sudo
    setup.security.passwordless-login setup.security.secure-boot
    system.screensaver trigger.toggle.screensaver-on trigger.toggle.screensaver-off
    appearance.branding.screensaver trigger.share learn.herdr-keybindings""".split()
path = root / "default/omarchy/omarchy-menu.jsonc"
menu = json.loads(re.sub(r",(\s*[}\]])", r"\1", re.sub(r"^\s*//.*$", "", path.read_text(), flags=re.M)))
for name in HIDE:
    gone = [k for k in menu if k == name or k.startswith(name + ".")]
    if not gone: print(f"menu: nothing to hide for {name}", file=sys.stderr)
    for k in gone: del menu[k]
menu["update.omarchy"]["label"] = "System"
path.write_text(json.dumps(menu, ensure_ascii=False, indent=2) + "\n")
for path in root.glob("default/i18n/*/menu.json"):          # drop the translated "Omarchy" label
    words = json.loads(path.read_text())
    if words.pop("update.omarchy", None): path.write_text(json.dumps(words, ensure_ascii=False, indent=2) + "\n")

# No screensaver; the lock timer stays. The dock is off until asked for, with only
# a browser and a terminal pinned.
path = root / "config/omarchy/shell.json"; shell = json.loads(path.read_text())
if "screensaver" not in shell["idle"]: sys.exit("shell.json: idle.screensaver is gone")
shell["idle"]["screensaver"] = 0
if "omarchy-browser" not in shell["dock"]["pinned"]: sys.exit("shell.json: dock pins changed")
shell["dock"].update(pinned=["omarchy-browser", "omarchy-terminal"], visibility="off")
path.write_text(json.dumps(shell, ensure_ascii=False, indent=2) + "\n")
# Omarchy ships these two in another package. Only Whelk's session reads this directory.
apps = root / "session-data/applications"; apps.mkdir(parents=True)
for name, label, command in ("browser", "Browser", "omarchy-launch-browser"), ("terminal", "Terminal", "xdg-terminal-exec"):
    (apps / f"omarchy-{name}.desktop").write_text(
        f"[Desktop Entry]\nType=Application\nName={label}\nIcon=omarchy-{name}\nExec={command}\n")
edit("shell/plugins/services/idle/Service.qml", ("defaultScreensaverSeconds: 150", "defaultScreensaverSeconds: 0"))

# Key bindings for Omarchy's preinstalled apps and DHH's web apps: off unless asked for.
edit("default/hypr/helpers.lua", (
    'return not file_exists((os.getenv("HOME") or "") .. "/.local/state/omarchy/preinstalls-removed")', "return false"))
edit("config/hypr/hyprland.lua", ("-- omarchy_preinstalled_bindings = false", "-- omarchy_preinstalled_bindings = true"))
edit("default/hypr/bindings/utilities.lua",
     ('o.bind("SUPER + CTRL + K", "Herdr keybindings", "omarchy-menu-herdr-keybindings")\n', ""),
     ('o.bind("SUPER + CTRL + S", "Share", { menu = "share" })\n', ""))

# Record into ~/Videos even if nothing has created it yet.
edit("bin/omarchy-capture-screenrecording", ('if [[ ! -d $OUTPUT_DIR ]]; then\n', 'mkdir -p "$OUTPUT_DIR"\nif [[ ! -d $OUTPUT_DIR ]]; then\n'))

# Recolored app icons stay in Whelk's own data directory, not in ~/.local/share
# where every desktop would pick them up.
edit("bin/omarchy-theme-set-icons", (
    'LINKS="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps"', 'LINKS="$CURRENT/share/icons/hicolor/scalable/apps"'))

# With Omarchy's Hyprland config, key bindings need the same data directories.
path = root / "default/hypr/envs.lua"; text = path.read_text()
path.write_text(text.rstrip("\n") + """

-- whelk: the theme's app icons and preferred terminal, as in /usr/lib/whelk/env
local data = paths.home .. "/.local/state/omarchy/current/share:" .. paths.omarchy_path .. "/session-data"
local dirs = os.getenv("XDG_DATA_DIRS") or "/usr/local/share:/usr/share"
if not dirs:find(data, 1, true) then dirs = data .. ":" .. dirs end
hl.env("XDG_DATA_DIRS", dirs)
""")

# Every start and restart of the shell goes through this script.
edit("bin/omarchy-launch-shell", ("run_shell() {\n", r""". /usr/lib/whelk/env

# The shell draws with the system's monospace font, which can be anything. Prefer
# the one it is designed for, in the shell alone, unless the user has set fonts.
if [[ -z ${FONTCONFIG_FILE:-} && ! -e ${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig ]]; then
  export FONTCONFIG_FILE="$OMARCHY_PATH/default/fonts/whelk-fonts.conf"
fi

run_shell() {
"""))

# These rewrite the user's own editor settings, note vaults and browser policy,
# which other desktops see too. Off unless asked for: omarchy-toggle theme-vscode
path = root / "bin/omarchy-theme-set"; text = path.read_text()
head, start, rest = text.partition("other_theme_commands=(\n"); body, end, tail = rest.partition("\n)\n")
apps = ["vscode", "obsidian", "browser"]
for app in apps:
    if body.count(f"  omarchy-theme-set-{app}\n") + body.endswith(f"  omarchy-theme-set-{app}") != 1: sys.exit(f"omarchy-theme-set: {app} moved")
    body = body.replace(f"  omarchy-theme-set-{app}\n", "")
path.write_text(head + start + body + end + f"""for app in {' '.join(apps)}; do
  if omarchy-toggle-enabled "theme-$app"; then other_theme_commands+=("omarchy-theme-set-$app"); fi
done
""" + tail)

# Notification buttons: the default video player, not Omarchy's own viewer and cutter.
for name, key in ("capture-screenrecording", "capture.recording"), ("chromium-ytdlp-host", "download."):
    opened, cut = ("Open", "Cut") if key.endswith("recording") else ("open", "cut")
    edit(f"bin/omarchy-{name}",
         (f'--action "$(omarchy-i18n {key}{opened})" omaview open', f'--action "$(omarchy-i18n {key}{opened})" xdg-open'),
         (f'      --action "$(omarchy-i18n {key}{cut})" omacut \\\n', ""))

# No border around the selection: it is still on screen when the picture is taken.
# A grey backdrop shows the selection on white and on dark screens. -B is the same
# color for the window and monitor boxes, which cover the backdrop.
edit("bin/omarchy-capture-region", ('$(slurp "$@"', '$(slurp -b "#808080b3" -B "#808080b3" -w 0 "$@"'))
for name in "text", "qr": edit(f"bin/omarchy-capture-{name}", ("$(slurp 2>", '$(slurp -b "#808080b3" -w 0 2>'))

# One instructions file for every coding agent replaces files other desktops use
# too: never as a side effect, and only after asking.
for name in "default-agent", "install-ai-cli":
    edit(f"bin/omarchy-{name}", ('omarchy-agent-instructions "$agent" >/dev/null || true\n', ""))
edit("bin/omarchy-default-agent", ("# The harness reads the shared ~/.agents/AGENTS.md from its first session.\n", ""))
edit("bin/omarchy-agent-instructions", ('mkdir -p "$(dirname "$canonical")"\n', """if [[ $edit == "true" ]]; then
  for harness in "${!links[@]}"; do
    target=${links[$harness]}
    [[ $harness == "freebuff" && ! -L $target ]] && continue
    [[ -d $(dirname "$target") && ! $target -ef $canonical ]] || continue
    answer=$(omarchy-menu-select "Use one instructions file for all agents?" \\
      "Yes, and keep my current files as .bak" "Cancel" -- --width 560) || exit 0
    [[ $answer == Yes* ]] || exit 0
    break
  done
fi

mkdir -p "$(dirname "$canonical")"
"""))

# Choosing a default browser changes the default and nothing else. Upstream also adds
# its extensions, writes browser policy in /etc, and installs a missing browser with both.
path = root / "bin/omarchy-default-browser"; text = path.read_text()
head, start, rest = text.partition('if omarchy-cmd-missing "$command"; then\n'); body, end, tail = rest.partition("\nfi\n")
if "omarchy-install-browser-extensions" not in body or "omarchy-install-browser" in tail: sys.exit("omarchy-default-browser: install step moved")
path.write_text(head + start + '  echo "$name is not installed." >&2\n  exit 1' + end + tail)
path = root / "default/omarchy/omarchy-menu.jsonc"; menu = json.loads(path.read_text())
commands = dict(re.findall(r'browser="([\w-]+)"; command="([\w-]+)"', head))
rows = {k.rpartition(".")[2]: v for k, v in menu.items() if k.startswith("setup.default.browser.")}
if not rows or rows.keys() != commands.keys(): sys.exit("omarchy-menu.jsonc: default browsers changed")
for name, row in rows.items(): row["when"] = f"omarchy-cmd-present {commands[name]}"
path.write_text(json.dumps(menu, ensure_ascii=False, indent=2) + "\n")

# Leave the session to another screen locker that already has it.
edit("bin/omarchy-shell", ('[[ -n ${OMARCHY_PATH:-} ]] || fail "OMARCHY_PATH is not set"\n', """if [[ "$1 $2" == "lock lock" ]] && /usr/lib/whelk/locked-elsewhere; then
  (( QUIET )) || echo "ok"
  exit 0
fi
[[ -n ${OMARCHY_PATH:-} ]] || fail "OMARCHY_PATH is not set"
"""))
edit("bin/omarchy-restart-shell", ("if omarchy-hyprland-session-locked; then\n", "if omarchy-hyprland-session-locked && ! /usr/lib/whelk/locked-elsewhere; then\n"))
# Whelk has no passwordless login, the other reason to skip the lock.
edit("bin/omarchy-system-sleep-lock", ("if omarchy-setup-security-passwordless-login --active; then\n", "if /usr/lib/whelk/locked-elsewhere 15; then\n"),
     ("""# When passwordless login is active, waking from sleep should also stay
# passwordless: skip locking, still reconcile clamshell state, and release the
# sleep inhibitor immediately.
""", """# whelk: another screen locker already has the session. hypridle may have started it
# only now, so wait 1.5 of the 4 seconds there are by default.
"""))

# Whelk's problems are not Omarchy's: never send its logs to their server.
edit("bin/omarchy-debug", ("""if ping -c 1 8.8.8.8 >/dev/null 2>&1; then
  OPTIONS=("Upload log" "${OPTIONS[@]}")
fi
""", ""))
path = root / "bin/omarchy-debug"; text = path.read_text()
head, start, rest = text.partition('  "Upload log")\n'); body, end, tail = rest.partition("    ;;\n")
if "logs.omarchy.org" not in body or "logs.omarchy.org" in tail: sys.exit("omarchy-debug: upload moved")
path.write_text(head + tail)
edit("default/agents/skills/omarchy-contribute/SKILL.md", ("""
# Interactive variant: `omarchy-debug` offers to upload the log to
# logs.omarchy.org (expires after 24h) and prints a shareable URL to
# include in the issue.
""", ""))

# The boot splash colors belong to Omarchy's login screen.
(root / "bin/omarchy-theme-set-splash").write_text("#!/bin/bash\n\n# omarchy:hidden=true\n\n# whelk: no boot splash to color.\nexit 0\n")

# Say "Whelk" where people read it: translations, key descriptions, plugin names,
# command help and messages. Code, paths, commands and authorship stay as they are.
def whelk(text): return re.sub(r"\b([Aa])n Omarchy", r"\1 Whelk", text).replace("Omarchy", "Whelk")

def reword(node):
    if isinstance(node, dict): return {whelk(k): reword(v) for k, v in node.items()}
    if isinstance(node, list): return [reword(v) for v in node]
    return whelk(node) if isinstance(node, str) else node

for path in sorted(root.glob("default/i18n/*/*.json")):
    words = json.loads(path.read_text()); manual = words.pop("learn.omarchy", None); words = reword(words)
    if manual:                                                      # opens Omarchy's own manual
        if path.parent.name == "en": manual["label"] = "Omarchy Manual"
        words["learn.omarchy"] = manual
    path.write_text(json.dumps(words, ensure_ascii=False, indent=2) + "\n")

def reword_lines(path, pattern):
    old = path.read_text(errors="surrogateescape")
    new = "".join(whelk(l) if "Omarchy" in l and re.search(pattern, l) else l for l in old.splitlines(True))
    if new != old: path.write_text(new, errors="surrogateescape")

for path in root.glob("default/hypr/**/*.lua"): reword_lines(path, r"^\s*o\.(bind|bind_toggle|bind_hold|rebind)\(")
for path in root.glob("shell/plugins/**/*manifest.json"): reword_lines(path, r'^\s*"(name|displayName|description)":')
blocked = {l.strip() for l in Path("blocked.txt").read_text().splitlines()}
for path in root.glob("bin/omarchy*"):
    # Skip the coding agents' own theme lists, where the theme is called Omarchy,
    # and tools for Omarchy's development.
    if path.name.removeprefix("omarchy-") not in blocked and not re.match(
            r"omarchy-(theme-set-(herdr|hermes|claude|pi|t3code|vscode|obsidian)|install-ai-|branch|channel|dev-|version-(branch|channel))", path.name):
        reword_lines(path, r"^# omarchy:summary=|^\s*(echo|printf|fail|die|warn|note|gum|usage|omarchy-notification-send)\b|\becho \"|\bGROUP_DESCRIPTIONS\[(?!branch|channel|dev)")
edit("bin/omarchy", ("\nOmarchy command center\n", "\nWhelk command center\n"), ("known to the Omarchy command", "known to the Whelk command"),
     ("Update Omarchy and system packages\n", "Update all packages with pacman\n"),
     ("  omarchy-debug               Print", "  omarchy doctor              Check that Whelk is set up and working\n  omarchy-debug               Print"))
edit("bin/omarchy-menu-keybindings", ("/Omarchy menu/", "/Whelk menu/"))
edit("bin/omarchy-launch-floating-terminal-with-presentation", ("--title=Omarchy", "--title=Whelk"))

path = root / "default/omarchy/omarchy-menu.jsonc"; menu = json.loads(path.read_text())
menu["learn.omarchy"]["label"] = "Omarchy Manual"; path.write_text(json.dumps(menu, ensure_ascii=False, indent=2) + "\n")
