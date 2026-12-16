// SPDX-License-Identifier: MIT
// XDG Desktop Portal Screenshot via libgio-2.0 on a dedicated GMainContext.
use crate::PortalScreenshotResult;
use std::{
    ffi::{CStr, CString, c_char, c_int, c_uint, c_void},
    ptr,
    sync::atomic::{AtomicU64, Ordering},
};

type Ptr = *mut c_void;
type GCallback = Option<unsafe extern "C" fn(Ptr) -> c_int>;
type GDBusSignalCallback = Option<
    unsafe extern "C" fn(
        Ptr,
        *const c_char,
        *const c_char,
        *const c_char,
        *const c_char,
        Ptr,
        Ptr,
    ),
>;

const G_BUS_TYPE_SESSION: c_int = 2;
const PORTAL_TIMEOUT_SECONDS: c_uint = 120;

#[repr(C)]
struct GError {
    domain: u32,
    code: c_int,
    message: *mut c_char,
}

unsafe extern "C" {
    fn g_bus_get_sync(bus_type: c_int, cancellable: Ptr, error: *mut *mut GError) -> Ptr;
    fn g_dbus_connection_get_unique_name(connection: Ptr) -> *const c_char;
    fn g_dbus_connection_signal_subscribe(
        connection: Ptr,
        sender: *const c_char,
        interface_name: *const c_char,
        member: *const c_char,
        object_path: *const c_char,
        arg0: *const c_char,
        flags: c_uint,
        callback: GDBusSignalCallback,
        user_data: Ptr,
        user_data_free_func: Ptr,
    ) -> c_uint;
    fn g_dbus_connection_signal_unsubscribe(connection: Ptr, subscription_id: c_uint);
    fn g_dbus_connection_call_sync(
        connection: Ptr,
        bus_name: *const c_char,
        object_path: *const c_char,
        interface_name: *const c_char,
        method_name: *const c_char,
        parameters: Ptr,
        reply_type: Ptr,
        flags: c_uint,
        timeout_msec: c_int,
        cancellable: Ptr,
        error: *mut *mut GError,
    ) -> Ptr;

    fn g_variant_new_string(string: *const c_char) -> Ptr;
    fn g_variant_new_boolean(value: c_int) -> Ptr;
    fn g_variant_new_variant(value: Ptr) -> Ptr;
    fn g_variant_new_dict_entry(key: Ptr, value: Ptr) -> Ptr;
    fn g_variant_new_array(child_type: Ptr, children: *const Ptr, n_children: usize) -> Ptr;
    fn g_variant_new_tuple(children: *const Ptr, n_children: usize) -> Ptr;
    fn g_variant_n_children(value: Ptr) -> usize;
    fn g_variant_get_child_value(value: Ptr, index: usize) -> Ptr;
    fn g_variant_get_uint32(value: Ptr) -> u32;
    fn g_variant_lookup_value(dictionary: Ptr, key: *const c_char, expected_type: Ptr) -> Ptr;
    fn g_variant_is_of_type(value: Ptr, gtype: *const c_char) -> c_int;
    fn g_variant_get_string(value: Ptr, length: *mut usize) -> *const c_char;
    fn g_variant_unref(value: Ptr);

    fn g_main_context_new() -> Ptr;
    fn g_main_context_push_thread_default(context: Ptr);
    fn g_main_context_pop_thread_default(context: Ptr);
    fn g_main_context_unref(context: Ptr);
    fn g_main_loop_new(context: Ptr, is_running: c_int) -> Ptr;
    fn g_main_loop_run(main_loop: Ptr);
    fn g_main_loop_quit(main_loop: Ptr);
    fn g_main_loop_unref(main_loop: Ptr);

    fn g_timeout_source_new_seconds(interval: c_uint) -> Ptr;
    fn g_source_set_callback(source: Ptr, func: GCallback, data: Ptr, notify: Ptr);
    fn g_source_attach(source: Ptr, context: Ptr) -> c_uint;
    fn g_source_destroy(source: Ptr);
    fn g_source_unref(source: Ptr);

    fn g_object_unref(object: Ptr);
    fn g_error_free(error: *mut GError);
}

struct PortalState {
    main_loop: Ptr,
    done: bool,
    response: u32,
    uri: String,
}

unsafe extern "C" fn on_portal_response(
    _conn: Ptr,
    _sender: *const c_char,
    _path: *const c_char,
    _iface: *const c_char,
    _signal: *const c_char,
    parameters: Ptr,
    user_data: Ptr,
) {
    let state = unsafe { &mut *(user_data as *mut PortalState) };
    if state.done {
        return;
    }
    state.done = true;
    state.response = 2;
    unsafe {
        if !parameters.is_null() && g_variant_n_children(parameters) >= 2 {
            let code_v = g_variant_get_child_value(parameters, 0);
            if !code_v.is_null() {
                state.response = g_variant_get_uint32(code_v);
                g_variant_unref(code_v);
            }
            let dict_v = g_variant_get_child_value(parameters, 1);
            if !dict_v.is_null() {
                let uri_v = g_variant_lookup_value(dict_v, c"uri".as_ptr(), ptr::null_mut());
                if !uri_v.is_null() {
                    if g_variant_is_of_type(uri_v, c"s".as_ptr()) != 0 {
                        let s = g_variant_get_string(uri_v, ptr::null_mut());
                        if !s.is_null() {
                            state.uri = CStr::from_ptr(s).to_string_lossy().into_owned();
                        }
                    }
                    g_variant_unref(uri_v);
                }
                g_variant_unref(dict_v);
            }
        }
        g_main_loop_quit(state.main_loop);
    }
}

unsafe extern "C" fn on_timeout(user_data: Ptr) -> c_int {
    let state = unsafe { &mut *(user_data as *mut PortalState) };
    if !state.done {
        state.done = true;
        state.response = 1;
        unsafe { g_main_loop_quit(state.main_loop) };
    }
    0 // G_SOURCE_REMOVE
}

fn take_gerror(err: *mut GError) -> String {
    if err.is_null() {
        return "Unknown D-Bus error".to_string();
    }
    unsafe {
        let msg = if (*err).message.is_null() {
            "Unknown D-Bus error".to_string()
        } else {
            CStr::from_ptr((*err).message).to_string_lossy().into_owned()
        };
        g_error_free(err);
        msg
    }
}

fn err_result(msg: impl Into<String>) -> PortalScreenshotResult {
    PortalScreenshotResult {
        status: "error".to_string(),
        uri: String::new(),
        error: msg.into(),
    }
}

pub fn screenshot() -> PortalScreenshotResult {
    static COUNTER: AtomicU64 = AtomicU64::new(1);

    unsafe {
        let ctx = g_main_context_new();
        if ctx.is_null() {
            return err_result("Failed to create GLib main context");
        }
        g_main_context_push_thread_default(ctx);

        let main_loop = g_main_loop_new(ctx, 0);
        if main_loop.is_null() {
            g_main_context_pop_thread_default(ctx);
            g_main_context_unref(ctx);
            return err_result("Failed to create GLib main loop");
        }

        let mut err: *mut GError = ptr::null_mut();
        let conn = g_bus_get_sync(G_BUS_TYPE_SESSION, ptr::null_mut(), &mut err);
        if conn.is_null() {
            let msg = take_gerror(err);
            g_main_loop_unref(main_loop);
            g_main_context_pop_thread_default(ctx);
            g_main_context_unref(ctx);
            return err_result(msg);
        }

        let unique_ptr = g_dbus_connection_get_unique_name(conn);
        if unique_ptr.is_null() {
            g_object_unref(conn);
            g_main_loop_unref(main_loop);
            g_main_context_pop_thread_default(ctx);
            g_main_context_unref(ctx);
            return err_result("Session bus has no unique name");
        }
        let sender = CStr::from_ptr(unique_ptr)
            .to_string_lossy()
            .trim_start_matches(':')
            .replace('.', "_");
        let seq = COUNTER.fetch_add(1, Ordering::Relaxed);
        let token = format!("gemini_{}_{}", std::process::id(), seq);
        let request_path = format!("/org/freedesktop/portal/desktop/request/{sender}/{token}");

        let token_c = CString::new(token).unwrap();
        let req_path_c = CString::new(request_path.clone()).unwrap();

        let mut state = Box::new(PortalState {
            main_loop,
            done: false,
            response: 2,
            uri: String::new(),
        });
        let state_ptr = (&mut *state) as *mut PortalState as Ptr;

        let mut sub_id = g_dbus_connection_signal_subscribe(
            conn,
            c"org.freedesktop.portal.Desktop".as_ptr(),
            c"org.freedesktop.portal.Request".as_ptr(),
            c"Response".as_ptr(),
            req_path_c.as_ptr(),
            ptr::null(),
            0,
            Some(on_portal_response),
            state_ptr,
            ptr::null_mut(),
        );

        let entries = [
            g_variant_new_dict_entry(
                g_variant_new_string(c"handle_token".as_ptr()),
                g_variant_new_variant(g_variant_new_string(token_c.as_ptr())),
            ),
            g_variant_new_dict_entry(
                g_variant_new_string(c"interactive".as_ptr()),
                g_variant_new_variant(g_variant_new_boolean(1)),
            ),
            g_variant_new_dict_entry(
                g_variant_new_string(c"modal".as_ptr()),
                g_variant_new_variant(g_variant_new_boolean(1)),
            ),
        ];
        let options = g_variant_new_array(ptr::null_mut(), entries.as_ptr(), entries.len());
        let tuple_items = [g_variant_new_string(c"".as_ptr()), options];
        let params = g_variant_new_tuple(tuple_items.as_ptr(), tuple_items.len());

        let reply = g_dbus_connection_call_sync(
            conn,
            c"org.freedesktop.portal.Desktop".as_ptr(),
            c"/org/freedesktop/portal/desktop".as_ptr(),
            c"org.freedesktop.portal.Screenshot".as_ptr(),
            c"Screenshot".as_ptr(),
            params,
            ptr::null_mut(),
            0,
            10_000,
            ptr::null_mut(),
            &mut err,
        );

        if reply.is_null() {
            let msg = take_gerror(err);
            if sub_id != 0 {
                g_dbus_connection_signal_unsubscribe(conn, sub_id);
            }
            g_object_unref(conn);
            g_main_loop_unref(main_loop);
            g_main_context_pop_thread_default(ctx);
            g_main_context_unref(ctx);
            return err_result(msg);
        }

        // Handle older portals that ignore handle_token and return a different object path.
        if g_variant_n_children(reply) >= 1 {
            let path_v = g_variant_get_child_value(reply, 0);
            if !path_v.is_null() {
                if g_variant_is_of_type(path_v, c"o".as_ptr()) != 0 {
                    let actual_ptr = g_variant_get_string(path_v, ptr::null_mut());
                    if !actual_ptr.is_null() {
                        let actual = CStr::from_ptr(actual_ptr).to_string_lossy();
                        if actual != request_path {
                            if sub_id != 0 {
                                g_dbus_connection_signal_unsubscribe(conn, sub_id);
                            }
                            sub_id = g_dbus_connection_signal_subscribe(
                                conn,
                                c"org.freedesktop.portal.Desktop".as_ptr(),
                                c"org.freedesktop.portal.Request".as_ptr(),
                                c"Response".as_ptr(),
                                actual_ptr,
                                ptr::null(),
                                0,
                                Some(on_portal_response),
                                state_ptr,
                                ptr::null_mut(),
                            );
                        }
                    }
                }
                g_variant_unref(path_v);
            }
        }
        g_variant_unref(reply);

        let timeout_src = g_timeout_source_new_seconds(PORTAL_TIMEOUT_SECONDS);
        g_source_set_callback(timeout_src, Some(on_timeout), state_ptr, ptr::null_mut());
        g_source_attach(timeout_src, ctx);

        g_main_loop_run(main_loop);

        g_source_destroy(timeout_src);
        g_source_unref(timeout_src);
        if sub_id != 0 {
            g_dbus_connection_signal_unsubscribe(conn, sub_id);
        }
        g_object_unref(conn);
        g_main_loop_unref(main_loop);
        g_main_context_pop_thread_default(ctx);
        g_main_context_unref(ctx);

        match state.response {
            0 if !state.uri.is_empty() => PortalScreenshotResult {
                status: "ok".to_string(),
                uri: state.uri.clone(),
                error: String::new(),
            },
            1 => PortalScreenshotResult {
                status: "cancelled".to_string(),
                uri: String::new(),
                error: String::new(),
            },
            _ => err_result("Screenshot portal failed or returned no image"),
        }
    }
}
