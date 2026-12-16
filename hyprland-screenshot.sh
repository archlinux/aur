#!/usr/bin/env bash
set -uo pipefail

VERSION="1.1.0"
DEFAULT_MODE="area"
DEFAULT_PREFIX="Screenshot"
DEFAULT_LOCATION="$HOME/Screenshots"
LOGFILE="${XDG_CACHE_HOME:-$HOME/.cache}/hyprland-screenshot.log"
PIDFILE="${XDG_RUNTIME_DIR:-/tmp}/hyprland-screenshot.pid"

mkdir -p "$(dirname "$LOGFILE")"
echo -e "\n=== $(date '+%F %T.%3N') - Starting screenshot (v$VERSION) ===" >> "$LOGFILE"

# === Track temp resources and background helpers for guaranteed cleanup ===
FREEZE_PID=""
FREEZE_FIFO=""
TMP_FULL=""

cleanup() {
  if [[ -n "$FREEZE_PID" ]] && kill -0 "$FREEZE_PID" 2>/dev/null; then
    kill "$FREEZE_PID" 2>/dev/null || true
    wait "$FREEZE_PID" 2>/dev/null || true
  fi
  [[ -n "$FREEZE_FIFO" ]] && rm -f "$FREEZE_FIFO"
  [[ -n "$TMP_FULL" ]] && rm -f "$TMP_FULL"
  if [[ -f "$PIDFILE" ]] && [[ "$(cat "$PIDFILE" 2>/dev/null || true)" == "$$" ]]; then
    rm -f "$PIDFILE"
  fi
}
trap cleanup EXIT INT TERM

# === Kill only a previous active instance (via PID file, never pgrep -f) ===
if [[ -f "$PIDFILE" ]]; then
  old_pid=$(cat "$PIDFILE" 2>/dev/null || true)
  if [[ -n "$old_pid" && "$old_pid" != "$$" && "$old_pid" =~ ^[0-9]+$ ]] && kill -0 "$old_pid" 2>/dev/null; then
    echo "Killing previous instance: $old_pid" >> "$LOGFILE"
    kill -TERM "$old_pid" 2>/dev/null || true
    sleep 0.05
  fi
fi
echo "$$" > "$PIDFILE"

# === Default config ===
MODE="$DEFAULT_MODE"
LOCATION="$DEFAULT_LOCATION"
PREFIX="$DEFAULT_PREFIX"
FILENAME_OVERRIDE=""
SOUND_ENABLED="true"
QUIET="false"
FREEZE="true"

# === Emoji / Notification Icon Check ===
EMOJI_CAM=""
EMOJI_ERR=""
if command -v fc-list >/dev/null 2>&1 && [[ -n "$(fc-list :charset=1f4f8 2>/dev/null || true)" ]]; then
  EMOJI_CAM="📸 "
  EMOJI_ERR="❌ "
fi

notify_err() {
  local title="$1"
  local body="${2:-}"
  echo "ERROR: $title${body:+ - $body}" >> "$LOGFILE"
  if [[ "$QUIET" == "false" ]] && command -v notify-send &>/dev/null; then
    notify-send -u critical -a Screenshot -i dialog-error "${EMOJI_ERR}${title}" "$body"
  fi
}

# === Dependency check ===
REQUIRED_COMMANDS=(grim slurp wl-copy hyprctl jq)
for cmd in "${REQUIRED_COMMANDS[@]}"; do
  if ! command -v "$cmd" &>/dev/null; then
    echo "⚠️  Required command '$cmd' not found. Please install it before running this script." >&2
    echo "Missing dependency: $cmd" >> "$LOGFILE"
  fi
done

# === Help ===
print_help() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Options:
  -m, --mode       MODE        Screenshot mode: area, window, monitor, all (default: $DEFAULT_MODE)
  -l, --location   PATH        Output directory (default: $DEFAULT_LOCATION)
  -p, --prefix     PREFIX      Prefix before timestamp (default: $DEFAULT_PREFIX)
  -n, --name       NAME        Full custom filename (no timestamp)
  -s, --sound      on|off      Enable or disable shutter sound (default: on)
      --freeze                 Freeze screen before area selection (default: on)
      --no-freeze              Disable screen freeze during area selection
  -q, --quiet                  Suppress notifications
  -v, --version                Print version and exit
  -h, --help                   Show this help message and exit
EOF
  exit 0
}

# === Parse CLI args ===
while [[ "$#" -gt 0 ]]; do
  case "$1" in
    -m|--mode) MODE="${2:?Missing value for $1}"; shift ;;
    -l|--location) LOCATION="${2:?Missing value for $1}"; shift ;;
    -p|--prefix) PREFIX="${2:?Missing value for $1}"; shift ;;
    -n|--name) FILENAME_OVERRIDE="${2:?Missing value for $1}"; shift ;;
    -s|--sound)
      case "${2:-}" in
        on|enable) SOUND_ENABLED="true" ;;
        off|disable) SOUND_ENABLED="false" ;;
        *) echo "❌ Invalid sound option: ${2:-}" >&2; print_help ;;
      esac
      shift ;;
    --freeze) FREEZE="true" ;;
    --no-freeze) FREEZE="false" ;;
    -q|--quiet) QUIET="true" ;;
    -v|--version) echo "hyprland-screenshot v$VERSION"; exit 0 ;;
    -h|--help) print_help ;;
    *) echo "Unknown option: $1" >&2; print_help ;;
  esac
  shift
done

echo "Mode: $MODE | Freeze: $FREEZE | Sound: $SOUND_ENABLED" >> "$LOGFILE"

# === Determine filename ===
mkdir -p "$LOCATION"
if [[ -n "$FILENAME_OVERRIDE" ]]; then
  FILENAME="$LOCATION/$FILENAME_OVERRIDE"
else
  TIMESTAMP=$(date '+%F_%H-%M-%S-%3N')
  FILENAME="$LOCATION/${PREFIX}-$TIMESTAMP.png"
fi
echo "Saving to: $FILENAME" >> "$LOGFILE"

# === Helper: find monitor currently under mouse cursor (safe across dynamic IDs, negative coords, scaling, rotation) ===
get_cursor_monitor() {
  local cursor monitors monitor=""
  cursor=$(hyprctl cursorpos -j 2>/dev/null || true)
  monitors=$(hyprctl monitors -j 2>/dev/null || true)

  if [[ -n "$cursor" && -n "$monitors" ]]; then
    monitor=$(jq -nr --argjson c "$cursor" --argjson ms "$monitors" '
      $ms[]
      | select((.disabled // false) == false)
      | (if ((.transform // 0) % 2) == 1
           then {w: (.height / (.scale // 1)), h: (.width / (.scale // 1))}
           else {w: (.width / (.scale // 1)),  h: (.height / (.scale // 1))}
         end) as $dim
      | select($c.x >= .x and $c.x < (.x + $dim.w) and $c.y >= .y and $c.y < (.y + $dim.h))
      | .name
    ' 2>/dev/null | head -n1)
  fi

  # Fallback 1: Hyprland's focused monitor (never index monitors array by .id!)
  if [[ -z "$monitor" && -n "$monitors" ]]; then
    monitor=$(printf '%s\n' "$monitors" | jq -r '.[] | select(.focused == true) | .name' 2>/dev/null | head -n1)
  fi

  # Fallback 2: activewindow's monitor matched by .id == .monitor
  if [[ -z "$monitor" && -n "$monitors" ]]; then
    local mon_id
    mon_id=$(hyprctl activewindow -j 2>/dev/null | jq -r '.monitor // empty' 2>/dev/null || true)
    if [[ -n "$mon_id" ]]; then
      monitor=$(printf '%s\n' "$monitors" | jq -r --argjson id "$mon_id" '.[] | select(.id == $id) | .name' 2>/dev/null | head -n1)
    fi
  fi

  printf '%s\n' "$monitor"
}

# === Helper: crop a pre-captured full-desktop image using slurp geometry ===
crop_precaptured() {
  local src="$1"
  local geom="$2"
  local dst="$3"
  local monitors meta min_x min_y scale x y w h cx cy cw ch

  monitors=$(hyprctl monitors -j 2>/dev/null || true)
  if [[ -z "$monitors" ]]; then
    return 1
  fi

  # grim stitches all enabled monitors starting at (min_x, min_y) at max scale across outputs
  read -r min_x min_y scale < <(printf '%s\n' "$monitors" | jq -r '
    [ .[] | select((.disabled // false) == false) ] as $ms
    | [
        ($ms | map(.x) | min),
        ($ms | map(.y) | min),
        ($ms | map(.scale // 1) | max)
      ] | @tsv
  ')

  # Parse "<x>,<y> <w>x<h>" (supports negative x/y like -3840,0)
  if [[ "$geom" =~ ^(-?[0-9]+),(-?[0-9]+)[[:space:]]+([0-9]+)x([0-9]+)$ ]]; then
    x="${BASH_REMATCH[1]}"
    y="${BASH_REMATCH[2]}"
    w="${BASH_REMATCH[3]}"
    h="${BASH_REMATCH[4]}"
  else
    return 1
  fi

  read -r cx cy cw ch < <(awk -v x="$x" -v y="$y" -v w="$w" -v h="$h" \
    -v mx="$min_x" -v my="$min_y" -v s="$scale" \
    'BEGIN {
      cx = int((x - mx) * s + 0.5); if (cx < 0) cx = 0;
      cy = int((y - my) * s + 0.5); if (cy < 0) cy = 0;
      cw = int(w * s + 0.5); if (cw < 1) cw = 1;
      ch = int(h * s + 0.5); if (ch < 1) ch = 1;
      printf "%d %d %d %d\n", cx, cy, cw, ch
    }')

  if command -v magick &>/dev/null; then
    magick "$src" -crop "${cw}x${ch}+${cx}+${cy}" +repage "$dst"
  elif command -v convert &>/dev/null; then
    convert "$src" -crop "${cw}x${ch}+${cx}+${cy}" +repage "$dst"
  elif command -v ffmpeg &>/dev/null; then
    ffmpeg -loglevel error -y -i "$src" -vf "crop=${cw}:${ch}:${cx}:${cy}" "$dst"
  else
    return 1
  fi
}

# === Helper: start wayfreeze and wait until all outputs are frozen ===
start_wayfreeze() {
  FREEZE_FIFO=$(mktemp -u "${XDG_RUNTIME_DIR:-/tmp}/hyprland-screenshot-freeze.XXXXXX")
  mkfifo "$FREEZE_FIFO"
  # Open FIFO read-write on FD 3 so open() never blocks even if wayfreeze exits early
  exec 3<>"$FREEZE_FIFO"
  wayfreeze --hide-cursor --after-freeze-cmd "printf 'ready\n' > '$FREEZE_FIFO'" 3>&- >/dev/null 2>&1 &
  FREEZE_PID=$!
  local ready=""
  IFS= read -r -t 3 ready <&3 || true
  exec 3>&-
  rm -f "$FREEZE_FIFO"
  FREEZE_FIFO=""
  [[ "$ready" == "ready" ]]
}

stop_wayfreeze() {
  if [[ -n "$FREEZE_PID" ]] && kill -0 "$FREEZE_PID" 2>/dev/null; then
    kill "$FREEZE_PID" 2>/dev/null || true
    wait "$FREEZE_PID" 2>/dev/null || true
  fi
  FREEZE_PID=""
}

# === Take screenshot ===
case "$MODE" in
  area)
    if [[ "$FREEZE" == "true" ]] && command -v wayfreeze &>/dev/null; then
      echo "Freezing screen with wayfreeze before slurp" >> "$LOGFILE"
      if ! start_wayfreeze; then
        echo "wayfreeze did not signal ready in time; continuing anyway" >> "$LOGFILE"
      fi
      GEOM=$(slurp 2>/dev/null || true)
      if [[ -z "$GEOM" ]]; then
        stop_wayfreeze
        notify_err "Screenshot cancelled" "No area selected"
        exit 1
      fi
      if [[ ! "$GEOM" =~ ^-?[0-9]+,-?[0-9]+[[:space:]]+[1-9][0-9]*x[1-9][0-9]*$ ]]; then
        stop_wayfreeze
        notify_err "Invalid region" "$GEOM"
        exit 1
      fi
      # Give compositor 1-2 frames to unmap slurp's selection layer before grim grabs pixels
      sleep 0.03
      grim -g "$GEOM" "$FILENAME"
      grim_rc=$?
      stop_wayfreeze
      if [[ "$grim_rc" -ne 0 || ! -s "$FILENAME" ]]; then
        rm -f "$FILENAME"
        notify_err "Screenshot failed" "grim failed to capture region"
        exit 1
      fi
      wl-copy < "$FILENAME"

    elif [[ "$FREEZE" == "true" ]] && (command -v magick &>/dev/null || command -v convert &>/dev/null || command -v ffmpeg &>/dev/null); then
      # Fallback without wayfreeze: capture full desktop BEFORE slurp steals focus, then crop
      echo "wayfreeze not found; pre-capturing full desktop before slurp and cropping" >> "$LOGFILE"
      TMP_FULL=$(mktemp "${XDG_RUNTIME_DIR:-/tmp}/hyprland-screenshot-full.XXXXXX.png")
      if ! grim "$TMP_FULL"; then
        notify_err "Screenshot failed" "Failed to pre-capture screen"
        exit 1
      fi
      GEOM=$(slurp 2>/dev/null || true)
      if [[ -z "$GEOM" ]]; then
        notify_err "Screenshot cancelled" "No area selected"
        exit 1
      fi
      if [[ ! "$GEOM" =~ ^-?[0-9]+,-?[0-9]+[[:space:]]+[1-9][0-9]*x[1-9][0-9]*$ ]]; then
        notify_err "Invalid region" "$GEOM"
        exit 1
      fi
      if ! crop_precaptured "$TMP_FULL" "$GEOM" "$FILENAME"; then
        notify_err "Screenshot failed" "Failed to crop pre-captured region"
        exit 1
      fi
      wl-copy < "$FILENAME"

    else
      GEOM=$(slurp 2>/dev/null || true)
      if [[ -z "$GEOM" ]]; then
        notify_err "Screenshot cancelled" "No area selected"
        exit 1
      fi
      if [[ ! "$GEOM" =~ ^-?[0-9]+,-?[0-9]+[[:space:]]+[1-9][0-9]*x[1-9][0-9]*$ ]]; then
        notify_err "Invalid region" "$GEOM"
        exit 1
      fi
      if ! grim -g "$GEOM" "$FILENAME" || [[ ! -s "$FILENAME" ]]; then
        rm -f "$FILENAME"
        notify_err "Screenshot failed" "grim failed to capture region"
        exit 1
      fi
      wl-copy < "$FILENAME"
    fi
    ;;

  window)
    ACTIVE=$(hyprctl activewindow -j 2>/dev/null || true)
    GEOM=$(printf '%s\n' "$ACTIVE" | jq -r '
      select(.address != null and .size[0] > 0 and .size[1] > 0)
      | "\(.at[0]),\(.at[1]) \(.size[0])x\(.size[1])"
    ' 2>/dev/null || true)
    if [[ -z "$GEOM" ]]; then
      notify_err "Screenshot failed" "No active window"
      exit 1
    fi
    if ! grim -g "$GEOM" "$FILENAME" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed to capture active window"
      exit 1
    fi
    wl-copy < "$FILENAME"
    ;;

  monitor)
    MONITOR=$(get_cursor_monitor)
    echo "Selected monitor: $MONITOR" >> "$LOGFILE"
    if [[ -z "$MONITOR" ]]; then
      notify_err "Screenshot failed" "Could not determine target monitor"
      exit 1
    fi
    if ! grim -o "$MONITOR" "$FILENAME" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed on monitor $MONITOR"
      exit 1
    fi
    wl-copy < "$FILENAME"
    ;;

  all)
    if ! grim "$FILENAME" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed to capture all monitors"
      exit 1
    fi
    wl-copy < "$FILENAME"
    ;;

  *)
    notify_err "Invalid screenshot mode: $MODE"
    exit 1
    ;;
esac

# === Play shutter sound ===
if [[ "$SOUND_ENABLED" == "true" ]] && command -v canberra-gtk-play &>/dev/null; then
  canberra-gtk-play -i camera-shutter -d "screenshot" >/dev/null 2>&1 &
fi

# === Notification ===
if [[ "$QUIET" == "false" && -f "$FILENAME" ]] && command -v notify-send &>/dev/null; then
  (
    action=$(notify-send -u normal -a Screenshot -i "$FILENAME" \
      --action=open="Open Image" \
      --action=folder="Show Folder" \
      "${EMOJI_CAM}Screenshot ($MODE) saved!" "$(basename "$FILENAME")")
    case "$action" in
      open)   xdg-open "$FILENAME" ;;
      folder) xdg-open "$(dirname "$FILENAME")" ;;
    esac
  ) &>/dev/null &
elif [[ "$QUIET" == "false" && ! -f "$FILENAME" ]]; then
  notify_err "Screenshot failed" "No file created"
  exit 1
fi

echo "✅ Done!" >> "$LOGFILE"
