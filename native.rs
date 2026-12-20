// SPDX-License-Identifier: MIT
use arboard::{Clipboard, GetExtLinux, LinuxClipboardKind};
use napi::{Env, Error, Result, Task, bindgen_prelude::AsyncTask};
use napi_derive::napi;
use std::sync::{Mutex, OnceLock};

#[path = "native-a11y.rs"]
mod a11y;
#[path = "native-portal.rs"]
mod portal;
#[path = "native-x11.rs"]
mod x11;

pub(crate) mod glib {
    use std::{
        ffi::{CStr, c_char, c_int, c_void},
        ops::Deref,
        ptr::{self, NonNull},
    };

    macro_rules! opaque {
        ($($vis:vis $name:ident),+ $(,)?) => {
            $(
                #[repr(C)]
                $vis struct $name {
                    _data: [u8; 0],
                    _marker: ::std::marker::PhantomData<(*mut u8, ::std::marker::PhantomPinned)>,
                }
            )+
        };
    }
    pub(crate) use opaque;

    #[repr(C)]
    pub struct GError {
        pub domain: u32,
        pub code: c_int,
        pub message: *mut c_char,
    }

    unsafe extern "C" {
        fn g_object_unref(object: *mut c_void);
        fn g_free(memory: *mut c_void);
        fn g_error_free(error: *mut GError);
    }

    /// Marker trait for GLib GObject subclasses released via `g_object_unref`.
    pub trait IsGObject {}

    /// Owned non-null GObject pointer; calls `g_object_unref` on drop.
    pub struct GObject<T: IsGObject>(NonNull<T>);

    impl<T: IsGObject> GObject<T> {
        pub fn from_raw(ptr: *mut T) -> Option<Self> {
            NonNull::new(ptr).map(Self)
        }

        pub fn as_ptr(&self) -> *mut T {
            self.0.as_ptr()
        }
    }

    impl<T: IsGObject> Drop for GObject<T> {
        fn drop(&mut self) {
            unsafe { g_object_unref(self.0.as_ptr().cast()) }
        }
    }

    /// Owned non-null GLib-allocated struct; calls `g_free` on drop.
    pub struct GBoxed<T>(NonNull<T>);

    impl<T> GBoxed<T> {
        pub fn from_raw(ptr: *mut T) -> Option<Self> {
            NonNull::new(ptr).map(Self)
        }
    }

    impl<T> Deref for GBoxed<T> {
        type Target = T;

        fn deref(&self) -> &T {
            unsafe { self.0.as_ref() }
        }
    }

    impl<T> Drop for GBoxed<T> {
        fn drop(&mut self) {
            unsafe { g_free(self.0.as_ptr().cast()) }
        }
    }

    /// Takes ownership of a GLib-allocated UTF-8 string, truncates to `max_chars`, and frees it.
    pub fn take_string(ptr: *mut c_char, max_chars: usize) -> String {
        let Some(ptr) = NonNull::new(ptr) else {
            return String::new();
        };
        unsafe {
            let text = CStr::from_ptr(ptr.as_ptr())
                .to_string_lossy()
                .chars()
                .take(max_chars)
                .collect();
            g_free(ptr.as_ptr().cast());
            text
        }
    }

    /// Out-parameter slot for `GError **` that always frees any reported error on drop.
    pub struct GErrorSlot(*mut GError);

    impl GErrorSlot {
        pub fn new() -> Self {
            Self(ptr::null_mut())
        }

        pub fn as_mut_ptr(&mut self) -> *mut *mut GError {
            &mut self.0
        }

        pub fn take_message(&mut self, fallback: &str) -> String {
            let Some(err) = NonNull::new(std::mem::replace(&mut self.0, ptr::null_mut())) else {
                return fallback.to_string();
            };
            unsafe {
                let msg = NonNull::new(err.as_ref().message)
                    .map(|m| CStr::from_ptr(m.as_ptr()).to_string_lossy().into_owned())
                    .unwrap_or_else(|| fallback.to_string());
                g_error_free(err.as_ptr());
                msg
            }
        }
    }

    impl Drop for GErrorSlot {
        fn drop(&mut self) {
            if !self.0.is_null() {
                unsafe { g_error_free(self.0) }
            }
        }
    }
}

#[napi(object)]
#[derive(Default, Clone)]
pub struct Bounds {
    pub x: i32,
    pub y: i32,
    pub width: i32,
    pub height: i32,
}

#[napi(object)]
#[derive(Default)]
pub struct AppInfo {
    pub app_name: String,
    pub process_name: String,
    pub window_title: String,
    pub hwnd: String,
    pub process_id: u32,
    pub bounds: Bounds,
}

#[napi(object)]
#[derive(Default)]
pub struct CaretPosition {
    pub x: i32,
    pub y: i32,
    pub width: i32,
    pub height: i32,
    pub hwnd: String,
    pub process_name: String,
    pub has_caret: bool,
}

#[napi(object)]
pub struct A11yElement {
    pub role: String,
    pub name: String,
    pub automation_id: String,
    pub value: String,
    pub bounds: Bounds,
}

#[napi(object)]
pub struct PortalScreenshotResult {
    pub status: String,
    pub uri: String,
    pub error: String,
}

pub struct PortalScreenshotTask;

impl Task for PortalScreenshotTask {
    type Output = PortalScreenshotResult;
    type JsValue = PortalScreenshotResult;

    fn compute(&mut self) -> Result<Self::Output> {
        Ok(portal::screenshot())
    }

    fn resolve(&mut self, _env: Env, output: Self::Output) -> Result<Self::JsValue> {
        Ok(output)
    }
}

#[napi]
pub fn portal_screenshot() -> AsyncTask<PortalScreenshotTask> {
    AsyncTask::new(PortalScreenshotTask)
}

fn wayland() -> bool {
    std::env::var("XDG_SESSION_TYPE").is_ok_and(|s| s == "wayland")
        || std::env::var_os("WAYLAND_DISPLAY").is_some_and(|s| !s.is_empty())
}

fn clipboard<T>(
    operation: impl FnOnce(&mut Clipboard) -> std::result::Result<T, arboard::Error>,
) -> Result<T> {
    // Keep ownership after injectUnicodeText returns. X11 clients request the text later.
    static CLIPBOARD: OnceLock<Mutex<Option<Clipboard>>> = OnceLock::new();
    let mut owner = CLIPBOARD
        .get_or_init(|| Mutex::new(None))
        .lock()
        .map_err(|_| Error::from_reason("Clipboard lock failed"))?;
    if owner.is_none() {
        *owner = Some(Clipboard::new().map_err(|e| Error::from_reason(e.to_string()))?);
    }
    operation(owner.as_mut().unwrap()).map_err(|e| Error::from_reason(e.to_string()))
}

#[napi]
pub fn ping() -> &'static str {
    "gemini-native-linux"
}

#[napi]
pub fn get_foreground_app_info() -> AppInfo {
    if !wayland() {
        if let Some(info) = x11::foreground() {
            return info;
        }
    }
    a11y::foreground().unwrap_or_default()
}

#[napi]
pub fn get_foreground_window_hwnd() -> String {
    get_foreground_app_info().hwnd
}

#[napi]
pub fn get_caret_position() -> CaretPosition {
    let info = get_foreground_app_info();
    let rect = a11y::caret();
    CaretPosition {
        x: rect.as_ref().map_or(0, |r| r.x),
        y: rect.as_ref().map_or(0, |r| r.y),
        width: rect.as_ref().map_or(2, |r| r.width.max(2)),
        height: rect.as_ref().map_or(20, |r| r.height.max(1)),
        has_caret: rect.is_some(),
        hwnd: info.hwnd,
        process_name: info.process_name,
    }
}

#[napi(js_name = "getActiveWindowA11yTree")]
pub fn get_active_window_a11y_tree() -> Vec<A11yElement> {
    a11y::elements()
}

#[napi]
pub fn get_selected_text() -> String {
    a11y::selection()
        .or_else(|| clipboard(|c| c.get().clipboard(LinuxClipboardKind::Primary).text()).ok())
        .unwrap_or_default()
}

#[napi]
pub fn set_foreground_window(hwnd: String) -> bool {
    if hwnd.starts_with("atspi:") {
        a11y::focus(&hwnd)
    } else if !wayland() {
        x11::focus(&hwnd)
    } else {
        false
    }
}

#[napi]
pub fn inject_unicode_text(text: String) -> Result<u32> {
    let text = text.replace('\r', "");
    if text.is_empty() {
        return Ok(0);
    }
    if !a11y::insert(&text) {
        if wayland() {
            return Err(Error::from_reason(
                "The target does not provide an AT-SPI editable text interface",
            ));
        }
        // Validate the active target and XTEST before changing the clipboard.
        let paste = x11::Paste::new().map_err(Error::from_reason)?;
        clipboard(|c| c.set_text(text.clone()))?;
        paste.send().map_err(Error::from_reason)?;
    }
    Ok(text.encode_utf16().count() as u32)
}

#[napi]
pub fn paste_ctrl_v() -> Result<bool> {
    if wayland() {
        return Err(Error::from_reason(
            "Keyboard injection requires an X11 session",
        ));
    }
    x11::Paste::new()
        .and_then(|p| p.send())
        .map_err(Error::from_reason)?;
    Ok(true)
}
