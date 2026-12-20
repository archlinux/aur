// SPDX-License-Identifier: MIT
// XDG Desktop Portal Screenshot via libgio-2.0 on a dedicated GMainContext.
use crate::{
    PortalScreenshotResult,
    glib::{self, GError, GErrorSlot, GObject, IsGObject},
};
use std::{
    cell::UnsafeCell,
    ffi::{CStr, CString, c_char, c_int, c_uint, c_void},
    marker::PhantomData,
    ptr::{self, NonNull},
    sync::atomic::{AtomicU64, Ordering},
};

const PORTAL_TIMEOUT_SECONDS: c_uint = 120;
const G_SOURCE_REMOVE: c_int = 0;

glib::opaque!(
    GDBusConnection,
    GCancellable,
    GVariant,
    GVariantType,
    GMainContext,
    GMainLoop,
    GSource,
);

impl IsGObject for GDBusConnection {}

type DBusConnection = GObject<GDBusConnection>;
type GSourceFunc = Option<unsafe extern "C" fn(*mut c_void) -> c_int>;
type GDestroyNotify = Option<unsafe extern "C" fn(*mut c_void)>;
type GDBusSignalCallback = Option<
    unsafe extern "C" fn(
        *mut GDBusConnection,
        *const c_char,
        *const c_char,
        *const c_char,
        *const c_char,
        *mut GVariant,
        *mut c_void,
    ),
>;

#[repr(C)]
#[derive(Copy, Clone)]
enum GBusType {
    Session = 2,
}

unsafe extern "C" {
    fn g_bus_get_sync(
        bus_type: GBusType,
        cancellable: *mut GCancellable,
        error: *mut *mut GError,
    ) -> *mut GDBusConnection;
    fn g_dbus_connection_get_unique_name(connection: *mut GDBusConnection) -> *const c_char;
    fn g_dbus_connection_signal_subscribe(
        connection: *mut GDBusConnection,
        sender: *const c_char,
        interface_name: *const c_char,
        member: *const c_char,
        object_path: *const c_char,
        arg0: *const c_char,
        flags: c_uint,
        callback: GDBusSignalCallback,
        user_data: *mut c_void,
        user_data_free_func: GDestroyNotify,
    ) -> c_uint;
    fn g_dbus_connection_signal_unsubscribe(connection: *mut GDBusConnection, subscription_id: c_uint);
    fn g_dbus_connection_call_sync(
        connection: *mut GDBusConnection,
        bus_name: *const c_char,
        object_path: *const c_char,
        interface_name: *const c_char,
        method_name: *const c_char,
        parameters: *mut GVariant,
        reply_type: *const GVariantType,
        flags: c_uint,
        timeout_msec: c_int,
        cancellable: *mut GCancellable,
        error: *mut *mut GError,
    ) -> *mut GVariant;

    fn g_variant_new_string(string: *const c_char) -> *mut GVariant;
    fn g_variant_new_boolean(value: c_int) -> *mut GVariant;
    fn g_variant_new_variant(value: *mut GVariant) -> *mut GVariant;
    fn g_variant_new_dict_entry(key: *mut GVariant, value: *mut GVariant) -> *mut GVariant;
    fn g_variant_new_array(
        child_type: *const GVariantType,
        children: *const *mut GVariant,
        n_children: usize,
    ) -> *mut GVariant;
    fn g_variant_new_tuple(children: *const *mut GVariant, n_children: usize) -> *mut GVariant;
    fn g_variant_n_children(value: *mut GVariant) -> usize;
    fn g_variant_get_child_value(value: *mut GVariant, index: usize) -> *mut GVariant;
    fn g_variant_get_uint32(value: *mut GVariant) -> u32;
    fn g_variant_lookup_value(
        dictionary: *mut GVariant,
        key: *const c_char,
        expected_type: *const GVariantType,
    ) -> *mut GVariant;
    fn g_variant_is_of_type(value: *mut GVariant, gtype: *const GVariantType) -> c_int;
    fn g_variant_get_string(value: *mut GVariant, length: *mut usize) -> *const c_char;
    fn g_variant_unref(value: *mut GVariant);

    fn g_main_context_new() -> *mut GMainContext;
    fn g_main_context_push_thread_default(context: *mut GMainContext);
    fn g_main_context_pop_thread_default(context: *mut GMainContext);
    fn g_main_context_unref(context: *mut GMainContext);
    fn g_main_loop_new(context: *mut GMainContext, is_running: c_int) -> *mut GMainLoop;
    fn g_main_loop_run(main_loop: *mut GMainLoop);
    fn g_main_loop_quit(main_loop: *mut GMainLoop);
    fn g_main_loop_unref(main_loop: *mut GMainLoop);

    fn g_timeout_source_new_seconds(interval: c_uint) -> *mut GSource;
    fn g_source_set_callback(
        source: *mut GSource,
        func: GSourceFunc,
        data: *mut c_void,
        notify: GDestroyNotify,
    );
    fn g_source_attach(source: *mut GSource, context: *mut GMainContext) -> c_uint;
    fn g_source_destroy(source: *mut GSource);
    fn g_source_unref(source: *mut GSource);
}

struct MainContext(NonNull<GMainContext>);

impl MainContext {
    fn new() -> Option<Self> {
        let ptr = NonNull::new(unsafe { g_main_context_new() })?;
        unsafe { g_main_context_push_thread_default(ptr.as_ptr()) };
        Some(Self(ptr))
    }

    fn as_ptr(&self) -> *mut GMainContext {
        self.0.as_ptr()
    }
}

impl Drop for MainContext {
    fn drop(&mut self) {
        unsafe {
            g_main_context_pop_thread_default(self.0.as_ptr());
            g_main_context_unref(self.0.as_ptr());
        }
    }
}

struct MainLoop(NonNull<GMainLoop>);

impl MainLoop {
    fn new(ctx: &MainContext) -> Option<Self> {
        NonNull::new(unsafe { g_main_loop_new(ctx.as_ptr(), 0) }).map(Self)
    }

    fn as_non_null(&self) -> NonNull<GMainLoop> {
        self.0
    }

    fn run(&self) {
        unsafe { g_main_loop_run(self.0.as_ptr()) }
    }
}

impl Drop for MainLoop {
    fn drop(&mut self) {
        unsafe { g_main_loop_unref(self.0.as_ptr()) }
    }
}

struct TimeoutSource(NonNull<GSource>);

impl TimeoutSource {
    fn attach(
        ctx: &MainContext,
        seconds: c_uint,
        func: GSourceFunc,
        data: *mut c_void,
    ) -> Option<Self> {
        let ptr = NonNull::new(unsafe { g_timeout_source_new_seconds(seconds) })?;
        unsafe {
            g_source_set_callback(ptr.as_ptr(), func, data, None);
            g_source_attach(ptr.as_ptr(), ctx.as_ptr());
        }
        Some(Self(ptr))
    }
}

impl Drop for TimeoutSource {
    fn drop(&mut self) {
        unsafe {
            g_source_destroy(self.0.as_ptr());
            g_source_unref(self.0.as_ptr());
        }
    }
}

/// Owned, non-floating `GVariant` released via `g_variant_unref`.
struct Variant(NonNull<GVariant>);

impl Variant {
    fn from_owned(ptr: *mut GVariant) -> Option<Self> {
        NonNull::new(ptr).map(Self)
    }

    fn as_ref(&self) -> VariantRef<'_> {
        VariantRef(self.0, PhantomData)
    }
}

impl Drop for Variant {
    fn drop(&mut self) {
        unsafe { g_variant_unref(self.0.as_ptr()) }
    }
}

/// Borrowed view of a `GVariant` (used for owned variants and callback arguments).
struct VariantRef<'a>(NonNull<GVariant>, PhantomData<&'a GVariant>);

impl<'a> VariantRef<'a> {
    unsafe fn from_raw(ptr: *mut GVariant) -> Option<Self> {
        NonNull::new(ptr).map(|p| Self(p, PhantomData))
    }

    fn n_children(&self) -> usize {
        unsafe { g_variant_n_children(self.0.as_ptr()) }
    }

    fn child(&self, index: usize) -> Option<Variant> {
        (index < self.n_children())
            .then(|| {
                Variant::from_owned(unsafe { g_variant_get_child_value(self.0.as_ptr(), index) })
            })
            .flatten()
    }

    fn lookup(&self, key: &CStr) -> Option<Variant> {
        Variant::from_owned(unsafe {
            g_variant_lookup_value(self.0.as_ptr(), key.as_ptr(), ptr::null())
        })
    }

    fn is_of_type(&self, ty: &CStr) -> bool {
        unsafe { g_variant_is_of_type(self.0.as_ptr(), ty.as_ptr().cast()) != 0 }
    }

    fn as_u32(&self) -> Option<u32> {
        self.is_of_type(c"u")
            .then(|| unsafe { g_variant_get_uint32(self.0.as_ptr()) })
    }

    fn as_cstr(&self, ty: &CStr) -> Option<&'a CStr> {
        if !self.is_of_type(ty) {
            return None;
        }
        let ptr = unsafe { g_variant_get_string(self.0.as_ptr(), ptr::null_mut()) };
        (!ptr.is_null()).then(|| unsafe { CStr::from_ptr(ptr) })
    }
}

/// Move-only floating `GVariant` consumed by a container constructor or `g_dbus_connection_call_sync`.
#[repr(transparent)]
struct FloatingVariant(*mut GVariant);

impl FloatingVariant {
    fn string(value: &CStr) -> Self {
        Self(unsafe { g_variant_new_string(value.as_ptr()) })
    }

    fn boolean(value: bool) -> Self {
        Self(unsafe { g_variant_new_boolean(c_int::from(value)) })
    }

    fn variant(value: Self) -> Self {
        Self(unsafe { g_variant_new_variant(value.0) })
    }

    fn dict_entry(key: Self, value: Self) -> Self {
        Self(unsafe { g_variant_new_dict_entry(key.0, value.0) })
    }

    fn array<const N: usize>(children: [Self; N]) -> Self {
        Self(unsafe { g_variant_new_array(ptr::null(), children.as_ptr().cast(), N) })
    }

    fn tuple<const N: usize>(children: [Self; N]) -> Self {
        Self(unsafe { g_variant_new_tuple(children.as_ptr().cast(), N) })
    }

    fn into_raw(self) -> *mut GVariant {
        self.0
    }
}

struct SignalSubscription<'a> {
    conn: &'a DBusConnection,
    id: c_uint,
}

impl Drop for SignalSubscription<'_> {
    fn drop(&mut self) {
        if self.id != 0 {
            unsafe { g_dbus_connection_signal_unsubscribe(self.conn.as_ptr(), self.id) }
        }
    }
}

impl DBusConnection {
    fn session() -> Result<Self, String> {
        let mut err = GErrorSlot::new();
        Self::from_raw(unsafe {
            g_bus_get_sync(GBusType::Session, ptr::null_mut(), err.as_mut_ptr())
        })
        .ok_or_else(|| err.take_message("Unknown D-Bus error"))
    }

    fn unique_name(&self) -> Option<String> {
        let ptr = unsafe { g_dbus_connection_get_unique_name(self.as_ptr()) };
        (!ptr.is_null()).then(|| unsafe { CStr::from_ptr(ptr).to_string_lossy().into_owned() })
    }

    fn subscribe_signal<'a>(
        &'a self,
        sender: &CStr,
        interface: &CStr,
        member: &CStr,
        object_path: &CStr,
        callback: GDBusSignalCallback,
        user_data: *mut c_void,
    ) -> SignalSubscription<'a> {
        let id = unsafe {
            g_dbus_connection_signal_subscribe(
                self.as_ptr(),
                sender.as_ptr(),
                interface.as_ptr(),
                member.as_ptr(),
                object_path.as_ptr(),
                ptr::null(),
                0,
                callback,
                user_data,
                None,
            )
        };
        SignalSubscription { conn: self, id }
    }

    fn call_sync(
        &self,
        bus_name: &CStr,
        object_path: &CStr,
        interface: &CStr,
        method: &CStr,
        params: FloatingVariant,
        timeout_msec: c_int,
    ) -> Result<Variant, String> {
        let mut err = GErrorSlot::new();
        Variant::from_owned(unsafe {
            g_dbus_connection_call_sync(
                self.as_ptr(),
                bus_name.as_ptr(),
                object_path.as_ptr(),
                interface.as_ptr(),
                method.as_ptr(),
                params.into_raw(),
                ptr::null(),
                0,
                timeout_msec,
                ptr::null_mut(),
                err.as_mut_ptr(),
            )
        })
        .ok_or_else(|| err.take_message("Unknown D-Bus error"))
    }
}

struct PortalState {
    main_loop: NonNull<GMainLoop>,
    done: bool,
    response: u32,
    uri: String,
}

unsafe extern "C" fn on_portal_response(
    _conn: *mut GDBusConnection,
    _sender: *const c_char,
    _path: *const c_char,
    _iface: *const c_char,
    _signal: *const c_char,
    parameters: *mut GVariant,
    user_data: *mut c_void,
) {
    let state = unsafe { &mut *user_data.cast::<PortalState>() };
    if state.done {
        return;
    }
    state.done = true;
    state.response = 2;

    if let Some(params) = unsafe { VariantRef::from_raw(parameters) }
        && params.n_children() >= 2
    {
        if let Some(code) = params.child(0).and_then(|v| v.as_ref().as_u32()) {
            state.response = code;
        }
        if let Some(dict_v) = params.child(1)
            && let Some(uri_v) = dict_v.as_ref().lookup(c"uri")
            && let Some(uri) = uri_v.as_ref().as_cstr(c"s")
        {
            state.uri = uri.to_string_lossy().into_owned();
        }
    }
    unsafe { g_main_loop_quit(state.main_loop.as_ptr()) };
}

unsafe extern "C" fn on_timeout(user_data: *mut c_void) -> c_int {
    let state = unsafe { &mut *user_data.cast::<PortalState>() };
    if !state.done {
        state.done = true;
        state.response = 1;
        unsafe { g_main_loop_quit(state.main_loop.as_ptr()) };
    }
    G_SOURCE_REMOVE
}

fn screenshot_inner() -> Result<PortalScreenshotResult, String> {
    static COUNTER: AtomicU64 = AtomicU64::new(1);

    // Declaration order controls reverse drop order:
    // timeout -> sub -> state -> conn -> main_loop -> ctx.
    let ctx = MainContext::new().ok_or("Failed to create GLib main context")?;
    let main_loop = MainLoop::new(&ctx).ok_or("Failed to create GLib main loop")?;
    let conn = DBusConnection::session()?;

    let sender = conn
        .unique_name()
        .ok_or("Session bus has no unique name")?
        .trim_start_matches(':')
        .replace('.', "_");
    let seq = COUNTER.fetch_add(1, Ordering::Relaxed);
    let token = format!("gemini_{}_{}", std::process::id(), seq);
    let request_path = format!("/org/freedesktop/portal/desktop/request/{sender}/{token}");

    let token_c = CString::new(token).map_err(|_| "Invalid portal token")?;
    let req_path_c = CString::new(request_path.as_str()).map_err(|_| "Invalid request path")?;

    let state = Box::new(UnsafeCell::new(PortalState {
        main_loop: main_loop.as_non_null(),
        done: false,
        response: 2,
        uri: String::new(),
    }));
    let state_ptr = state.get().cast::<c_void>();

    let mut sub = conn.subscribe_signal(
        c"org.freedesktop.portal.Desktop",
        c"org.freedesktop.portal.Request",
        c"Response",
        &req_path_c,
        Some(on_portal_response),
        state_ptr,
    );

    let options = FloatingVariant::array([
        FloatingVariant::dict_entry(
            FloatingVariant::string(c"handle_token"),
            FloatingVariant::variant(FloatingVariant::string(&token_c)),
        ),
        FloatingVariant::dict_entry(
            FloatingVariant::string(c"interactive"),
            FloatingVariant::variant(FloatingVariant::boolean(true)),
        ),
        FloatingVariant::dict_entry(
            FloatingVariant::string(c"modal"),
            FloatingVariant::variant(FloatingVariant::boolean(true)),
        ),
    ]);
    let params = FloatingVariant::tuple([FloatingVariant::string(c""), options]);

    let reply = conn.call_sync(
        c"org.freedesktop.portal.Desktop",
        c"/org/freedesktop/portal/desktop",
        c"org.freedesktop.portal.Screenshot",
        c"Screenshot",
        params,
        10_000,
    )?;

    // Handle older portals that ignore handle_token and return a different object path.
    if let Some(path_v) = reply.as_ref().child(0)
        && let Some(actual) = path_v.as_ref().as_cstr(c"o")
        && actual.to_string_lossy() != request_path
    {
        sub = conn.subscribe_signal(
            c"org.freedesktop.portal.Desktop",
            c"org.freedesktop.portal.Request",
            c"Response",
            actual,
            Some(on_portal_response),
            state_ptr,
        );
    }
    drop(reply);

    let timeout = TimeoutSource::attach(&ctx, PORTAL_TIMEOUT_SECONDS, Some(on_timeout), state_ptr)
        .ok_or("Failed to create portal timeout source")?;

    main_loop.run();

    // Unregister callbacks before taking exclusive ownership of `state`.
    drop(timeout);
    drop(sub);

    let state = state.into_inner();
    match state.response {
        0 if !state.uri.is_empty() => Ok(PortalScreenshotResult {
            status: "ok".to_string(),
            uri: state.uri,
            error: String::new(),
        }),
        1 => Ok(PortalScreenshotResult {
            status: "cancelled".to_string(),
            uri: String::new(),
            error: String::new(),
        }),
        _ => Err("Screenshot portal failed or returned no image".to_string()),
    }
}

pub fn screenshot() -> PortalScreenshotResult {
    screenshot_inner().unwrap_or_else(|error| PortalScreenshotResult {
        status: "error".to_string(),
        uri: String::new(),
        error,
    })
}
