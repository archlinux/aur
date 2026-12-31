---@meta hotkey-hub
-- Generated from the comments in crates/script/src, don't edit it: cargo run -p api-docs
--
-- Types of every function hotkey-hub gives to a config.
--
-- Rules used everywhere:
-- * required arguments go first, in order; everything optional goes to the last `opts` table
-- * the PC is always the first argument of a remote command
-- * a call returns when the PC has answered, so the next line runs after it
-- * a failed call throws. Use `try(func)` to continue after an error. Stopping a shortcut (pausable / restart) can't be caught: the script just doesn't run any further
-- * wrong types are reported by the editor and at run time. A misspelled key in `opts` only fails at run time, the editor can't detect it
-- * commands outside of shortcuts run once, each time the config loads. A config without shortcuts is a script: the app runs it and exits
-- * all times are in milliseconds, all deviations are fractions 0..1 (0.2 = ±20%)
-- * standard Lua is available too, but `print(...)` goes to the log of the app

-------------------------------------------------------------------------------
-- Setup: called while the config is loading
-------------------------------------------------------------------------------

---Name of a PC: one of the keys of `ips` in `config{}`. Or its address: "192.168.1.2", "192.168.1.2:5001", "host.name".
---@alias Pc string

---@class RgbConfig Keyboard lights showing which shortcuts are running. Needs a running OpenRGB server
---@field deviceName string Name of the keyboard, see `openrgb --list-devices`
---@field clientName? string Name of this app in OpenRGB. Default "RPC"
---@field onLed? string Color while the shortcut is running. Default "#00FF00"
---@field offLed? string Color while it's not running. Default "#000000"
---@field errorLed? string Color after it failed. Default "#FF0000"
---@field serverAddr? string Default "localhost"
---@field serverPort? integer Default 6742
---@field keyMapFn? fun(ledName: string): string Turns an OpenRGB key name into our `Key`. The default works for HyperX

---@class HubConfig
---@field ips? table<Pc, string> PC name to its address: "192.168.1.2", "host.name" or "192.168.1.2:5001". All of them are checked when the config loads
---@field name? string Name of this config in logs and in the window title
---@field clientPort? integer Port of addresses without a port. Default 5000
---@field httpRequest? integer Timeout of a request to a PC. Default 6000
---@field httpRequestInit? integer Timeout of the first request that checks every PC. Default 3000
---@field rgb? RgbConfig

---Describes the PCs and the app settings. Can be left out if commands use addresses instead of PC names.
---Goes before all commands, and only once.
---@param settings HubConfig
function config(settings) end

---@class ShortcutOpts
---@field behaviour? "stacking" | "pausable" | "restart" What to do when it's pressed again while still running. "stacking" (default): run one more. "pausable": stop it. "restart": stop it and start again
---@field groupWith? string Shortcuts with the same group stop / restart each other. Only for "pausable" and "restart"

---Runs `func` when the keys are pressed on this PC.
---Needs 1 to 3 modifiers and a key: "Alt+1", "Ctrl+Shift+F5". The same keys twice is an error.
---@param keys string
---@param name string Shown in logs
---@param func fun()
---@param opts? ShortcutOpts
function shortcut(keys, name, func, opts) end

-------------------------------------------------------------------------------
-- Flow
-------------------------------------------------------------------------------

---@class DelayOpts
---@field deviation? number Randomness of `ms`: 0.2 turns 1000 into 800..1200
---@field hugeDelay? number Extra time added from time to time
---@field hugeDelayChance? number How often `hugeDelay` is added, 0..1
---@field hugeDelayDeviation? number Randomness of `hugeDelay`

---Waits. It's the only function that waits, nothing else adds delays on its own.
---@param ms number
---@param opts? DelayOpts
function delay(ms, opts) end

---@class TransactionOpts
---@field priority? integer Lower runs sooner among the waiting ones, same priority is first come first served. Default 0

---Runs `func` while holding the lock `name`. Other transactions with this name wait until it's done, including its delays.
---Name it after a PC to keep that PC busy. A nested transaction with the same name doesn't wait for itself.
---The lock is always released, also when `func` fails or the shortcut is stopped.
---@param name string
---@param func fun()
---@param opts? TransactionOpts
function transaction(name, func, opts) end

---Runs all functions at the same time and waits for all of them.
---If one fails, `threads` throws right away. The others keep running until the shortcut ends.
---@param ... fun()
function threads(...) end

---Runs functions one after another in the given order:
---"random": a new random order every time. "reverse": the last one goes first, the next call goes from first to last, and so on.
---The direction of "reverse" is remembered per line of the config that calls it.
---@param policy "random" | "reverse"
---@param ... fun()
function shuffle(policy, ...) end

---Runs `func`. If something in it fails, the rest of `func` is skipped, the error is logged and the script goes on.
---Stopping the shortcut isn't an error: `catch` isn't called and nothing after it runs.
---@param func fun()
---@param catch? fun(message: string) Called with the error
---@return boolean ok false if it failed
function try(func, catch) end

-------------------------------------------------------------------------------
-- Remote: keyboard, mouse, windows and processes
-------------------------------------------------------------------------------

---Keys that can be held in a shortcut.
---@alias ModifierKey
---| "control"
---| "right_control"
---| "alt"
---| "right_alt"
---| "shift"
---| "right_shift"
---| "meta"
---| "right_meta"
---| "win"
---| "right_win"
---| "cmd"
---| "right_cmd"
---| "fn"

---Any key that can be pressed on a remote PC.
---@alias Key
---| ModifierKey
---| "a"
---| "b"
---| "c"
---| "d"
---| "e"
---| "f"
---| "g"
---| "h"
---| "i"
---| "j"
---| "k"
---| "l"
---| "m"
---| "n"
---| "o"
---| "p"
---| "q"
---| "r"
---| "s"
---| "t"
---| "u"
---| "v"
---| "w"
---| "x"
---| "y"
---| "z"
---| "0"
---| "1"
---| "2"
---| "3"
---| "4"
---| "5"
---| "6"
---| "7"
---| "8"
---| "9"
---| "f1"
---| "f2"
---| "f3"
---| "f4"
---| "f5"
---| "f6"
---| "f7"
---| "f8"
---| "f9"
---| "f10"
---| "f11"
---| "f12"
---| "f13"
---| "f14"
---| "f15"
---| "f16"
---| "f17"
---| "f18"
---| "f19"
---| "f20"
---| "f21"
---| "f22"
---| "f23"
---| "f24"
---| "backspace"
---| "delete"
---| "return"
---| "enter"
---| "tab"
---| "escape"
---| "space"
---| "insert"
---| "print_screen"
---| "home"
---| "end"
---| "page_up"
---| "page_down"
---| "up"
---| "down"
---| "left"
---| "right"
---| "caps_lock"
---| "num_lock"
---| "scroll_lock"
---| "add"
---| "subtract"
---| "multiply"
---| "divide"
---| "clear"
---| "numpad_0"
---| "numpad_1"
---| "numpad_2"
---| "numpad_3"
---| "numpad_4"
---| "numpad_5"
---| "numpad_6"
---| "numpad_7"
---| "numpad_8"
---| "numpad_9"
---| "numpad_decimal"
---| ","
---| "."
---| "/"
---| ";"
---| "'"
---| "["
---| "]"
---| "\\"
---| "-"
---| "="
---| "`"
---| "audio_mute"
---| "audio_vol_down"
---| "audio_vol_up"
---| "audio_play"
---| "audio_stop"
---| "audio_pause"
---| "audio_prev"
---| "audio_next"
---| "audio_rewind"
---| "audio_forward"
---| "audio_repeat"
---| "audio_random"
---| "lights_mon_up"
---| "lights_mon_down"
---| "lights_kbd_toggle"
---| "lights_kbd_up"
---| "lights_kbd_down"
---| "menu"
---| "pause"

---@class KeyPressOpts
---@field holdKeys? Key | Key[] Keys held meanwhile, e.g. "alt" or {"alt", "control"}
---@field duration? integer How long the key is down. At least 50
---@field durationDeviation? number Randomness of `duration`

---Presses a key, or several keys at once.
---@param pc Pc
---@param key Key | Key[]
---@param opts? KeyPressOpts
function keyPress(pc, key, opts) end

---@class TypeTextOpts
---@field keyDelay? integer Time between characters. Default 100
---@field keyDelayDeviation? number Randomness of `keyDelay`. Default 0.1

---Types the text character by character.
---@param pc Pc
---@param text string
---@param opts? TypeTextOpts
function typeText(pc, text, opts) end

---Switches the keyboard layout.
---@param pc Pc
---@param layout string Two letter code: "us", "ua", "de"...
function setKeyboardLayout(pc, layout) end

---@class MouseClickOpts
---@field button? "LEFT" | "RIGHT" | "MIDDLE" Default "LEFT"

---Clicks where the cursor is now.
---@param pc Pc
---@param opts? MouseClickOpts
function mouseClick(pc, opts) end

---@class MouseMoveOpts
---@field pixelsPerIteration? number Default 20
---@field delayBetweenIterations? number Higher is slower
---@field destinationRandomX? number Maximum random offset from x in pixels
---@field destinationRandomY? number Maximum random offset from y in pixels
---@field curveIntensity? number How much the path bends
---@field curveIntensityDeviation? number Makes every path different

---Moves the cursor like a human: small steps along a curve.
---@param pc Pc
---@param x number
---@param y number
---@param opts? MouseMoveOpts
function mouseMove(pc, x, y, opts) end

---Jumps to the point and left-clicks, without a human-like movement.
---@param pc Pc
---@param x number
---@param y number
function mouseMoveLeftClick(pc, x, y) end

---Brings the window to the front.
---@param pc Pc
---@param wid integer Window id
function focusWindow(pc, wid) end

---Focuses the first window of a process.
---@param pc Pc
---@param pid integer Process id
function focusProcessWindow(pc, pid) end

---@class Bounds Window or monitor position and size in pixels
---@field x integer
---@field y integer
---@field width integer
---@field height integer

---Moves and resizes the window.
---@param pc Pc
---@param wid integer
---@param bounds Bounds
function setWindowBounds(pc, wid, bounds) end

---@class LaunchExeOpts
---@field arguments? string[]
---@field waitTillFinish? boolean Wait until the program exits. Fails if it takes longer than `waitTimeout`
---@field waitTimeout? integer Default 300

---Starts a program.
---@param pc Pc
---@param path string Full path of the program
---@param opts? LaunchExeOpts
---@return integer pid
function launchExe(pc, path, opts) end

---Kills every process with this name.
---@param pc Pc
---@param name string
function killExeByName(pc, name) end

---Kills the process.
---@param pc Pc
---@param pid integer
function killExeByPid(pc, pid) end

---@class FileToUpload Needs exactly one of `srcPath`, `srcBin` and `srcB64`
---@field srcPath? string File or folder on this PC. A relative path starts at the folder of the config
---@field srcBin? string Content of the file, any Lua string
---@field srcB64? string Content of the file in base64
---@field destPath? string Full path on the remote PC, or a path inside of its Downloads folder: "a.txt", "maps/a.txt". If it ends with / the file keeps its name and goes into this folder. Default is the name from `srcPath`
---@field user? string Who will own the file. On Linux only root can choose another user
---@field permissions? string Like in chmod, e.g. "755". Only for Linux PCs. For a folder it's set on all files in it

---@class UploadFileOpts
---@field overwrite? boolean Replace files that exist. Default false, then they are an error

---@class UploadedFile Saved file or created folder
---@field path string Full path on the remote PC
---@field size integer In bytes

---Copies files and folders to the PC. Missing folders are created there.
---If one file fails, the files before it stay. Needs http-remote-pc-control written in Rust.
---@param pc Pc
---@param files FileToUpload | FileToUpload[] One or several
---@param opts? UploadFileOpts
---@return UploadedFile[] saved Where the files are now
function uploadFile(pc, files, opts) end

-------------------------------------------------------------------------------
-- Info: these return a value
-------------------------------------------------------------------------------

---Checks whether the PC answers. Doesn't throw if it's unreachable.
---@param pc Pc
---@return boolean
function ping(pc) end

---@class WindowInfo
---@field wid integer
---@field title string
---@field bounds Bounds
---@field parentWid integer
---@field opacity number
---@field pid? integer
---@field path? string

---The window that has the focus.
---@param pc Pc
---@return WindowInfo
function getActiveWindow(pc) end

---Title, position and process of a window.
---@param pc Pc
---@param wid integer
---@return WindowInfo
function getWindow(pc, wid) end

---Ids of all processes with this name.
---@param pc Pc
---@param name string "L2" on Windows, "l2.exe" on Linux
---@return integer[] pids
function getPidsByName(pc, name) end

---Windows of one process.
---@param pc Pc
---@param pid integer
---@return integer[] wids
function getWindowsIdByPid(pc, pid) end

---Windows of several processes: the first item is a list of windows of the first pid, and so on.
---@param pc Pc
---@param pids integer[]
---@return integer[][] wids
function getWindowsIdByMultiplePids(pc, pids) end

---@class ProcessMemory In bytes
---@field workingSetSize integer
---@field peakWorkingSetSize integer
---@field privateUsage integer
---@field pageFileUsage integer

---@class ProcessTimes In 100ns units, `creationTime` is counted from 1601-01-01
---@field creationTime integer
---@field kernelTime integer
---@field userTime integer

---@class ProcessInfo
---@field pid integer
---@field parentPid integer
---@field path string
---@field isElevated boolean
---@field threadCount integer
---@field memory ProcessMemory
---@field times ProcessTimes
---@field wids integer[]

---Path, memory, windows and more of a process.
---@param pc Pc
---@param pid integer
---@return ProcessInfo
function getProcessInfo(pc, pid) end

---Ids of all monitors.
---@param pc Pc
---@return integer[] mids
function getMonitors(pc) end

---@class MonitorInfo
---@field bounds Bounds
---@field workArea Bounds
---@field scale number
---@field isPrimary boolean

---Position and scale of a monitor.
---@param pc Pc
---@param mid integer
---@return MonitorInfo
function getMonitorInfo(pc, mid) end

-------------------------------------------------------------------------------
-- Prompts: ask the user in the terminal of this app
--
-- One prompt at a time: asking while another one is open is an error. Esc and Ctrl+C are errors too.
-------------------------------------------------------------------------------

---Pick one: `local pc = promptSelect("Which PC?", {"msi", "asus"})`
---@param message string
---@param choices string[]
---@return string selected
function promptSelect(message, choices) end

---Pick any number of items.
---@param message string
---@param choices string[]
---@return string[] selected
function promptMultiselect(message, choices) end

---Asks for a line of text.
---@param message string
---@param initial? string
---@return string
function promptText(message, initial) end

---Asks for a line of text and shows `*` instead of it.
---@param message string
---@return string
function promptPassword(message) end

---Asks for a number.
---@param message string
---@param initial? number
---@return number
function promptNumber(message, initial) end

---Asks for yes or no.
---@param message string
---@param initial? boolean
---@return boolean
function promptConfirm(message, initial) end

-------------------------------------------------------------------------------
-- App
-------------------------------------------------------------------------------

---Sets the global variable `name` and saves it to variables.json.
---Saved variables are already set as globals when any config starts, so they survive restarts and config switches.
---Other globals are lost on reload.
---@param name string
---@param value string | number | boolean | table | nil nil removes it
function persistVariable(name, value) end

---Loads another config. Without a path reloads the current one. A relative path starts at the current config.
---The shortcut that called it finishes with the old config. A config without shortcuts only runs, the current one stays.
---@param path? string
function reloadConfig(path) end

---Loads another variables file. Without a path reloads the current one.
---@param path? string
function reloadVariables(path) end

---Shows the configs loaded before and loads the selected one.
---@param message? string Default "Select config file"
function promptConfig(message) end

---Current time in milliseconds.
---@return integer
function now() end

---OS of this PC, not of the remote one.
---@type "win32" | "linux"
platform = nil
