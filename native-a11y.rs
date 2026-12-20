// SPDX-License-Identifier: MIT
// AT-SPI calls remain on the calling thread. Each scan has a time and node limit.
use crate::{
    A11yElement, AppInfo, Bounds,
    glib::{self, GBoxed, GError, GObject, IsGObject},
};
use std::{
    collections::VecDeque,
    ffi::{CStr, CString, c_char, c_int, c_uint},
    ptr,
    sync::{Mutex, OnceLock},
    time::{Duration, Instant},
};

static LOCK: Mutex<()> = Mutex::new(());

glib::opaque!(
    AtspiAccessible,
    AtspiStateSet,
    AtspiComponent,
    AtspiText,
    AtspiEditableText,
);

impl IsGObject for AtspiAccessible {}
impl IsGObject for AtspiStateSet {}
impl IsGObject for AtspiComponent {}
impl IsGObject for AtspiText {}
impl IsGObject for AtspiEditableText {}

type Accessible = GObject<AtspiAccessible>;
type StateSet = GObject<AtspiStateSet>;
type Component = GObject<AtspiComponent>;
type Text = GObject<AtspiText>;
type EditableText = GObject<AtspiEditableText>;

#[repr(C)]
#[derive(Copy, Clone)]
enum AtspiState {
    Active = 1,
    Focused = 12,
    Showing = 25,
}

#[repr(C)]
#[derive(Copy, Clone)]
enum AtspiCoordType {
    Screen = 0,
}

#[repr(C)]
struct AtspiRect {
    x: c_int,
    y: c_int,
    width: c_int,
    height: c_int,
}

#[repr(C)]
struct AtspiRange {
    start_offset: c_int,
    end_offset: c_int,
}

unsafe extern "C" {
    fn atspi_init() -> c_int;
    fn atspi_set_timeout(timeout: c_int, startup: c_int);
    fn atspi_get_desktop(index: c_int) -> *mut AtspiAccessible;
    fn atspi_accessible_clear_cache_single(object: *mut AtspiAccessible);
    fn atspi_accessible_get_child_count(
        object: *mut AtspiAccessible,
        error: *mut *mut GError,
    ) -> c_int;
    fn atspi_accessible_get_child_at_index(
        object: *mut AtspiAccessible,
        index: c_int,
        error: *mut *mut GError,
    ) -> *mut AtspiAccessible;
    fn atspi_accessible_get_name(
        object: *mut AtspiAccessible,
        error: *mut *mut GError,
    ) -> *mut c_char;
    fn atspi_accessible_get_role_name(
        object: *mut AtspiAccessible,
        error: *mut *mut GError,
    ) -> *mut c_char;
    fn atspi_accessible_get_state_set(object: *mut AtspiAccessible) -> *mut AtspiStateSet;
    fn atspi_accessible_get_process_id(
        object: *mut AtspiAccessible,
        error: *mut *mut GError,
    ) -> c_uint;
    fn atspi_accessible_get_component_iface(object: *mut AtspiAccessible) -> *mut AtspiComponent;
    fn atspi_accessible_get_text_iface(object: *mut AtspiAccessible) -> *mut AtspiText;
    fn atspi_accessible_get_editable_text_iface(
        object: *mut AtspiAccessible,
    ) -> *mut AtspiEditableText;
    fn atspi_state_set_contains(object: *mut AtspiStateSet, state: AtspiState) -> c_int;
    fn atspi_component_get_extents(
        object: *mut AtspiComponent,
        coord: AtspiCoordType,
        error: *mut *mut GError,
    ) -> *mut AtspiRect;
    fn atspi_component_grab_focus(
        object: *mut AtspiComponent,
        error: *mut *mut GError,
    ) -> c_int;
    fn atspi_text_get_caret_offset(object: *mut AtspiText, error: *mut *mut GError) -> c_int;
    fn atspi_text_set_caret_offset(
        object: *mut AtspiText,
        offset: c_int,
        error: *mut *mut GError,
    ) -> c_int;
    fn atspi_text_get_character_extents(
        object: *mut AtspiText,
        offset: c_int,
        coord: AtspiCoordType,
        error: *mut *mut GError,
    ) -> *mut AtspiRect;
    fn atspi_text_get_text(
        object: *mut AtspiText,
        start: c_int,
        end: c_int,
        error: *mut *mut GError,
    ) -> *mut c_char;
    fn atspi_text_get_n_selections(object: *mut AtspiText, error: *mut *mut GError) -> c_int;
    fn atspi_text_get_selection(
        object: *mut AtspiText,
        index: c_int,
        error: *mut *mut GError,
    ) -> *mut AtspiRange;
    fn atspi_editable_text_delete_text(
        object: *mut AtspiEditableText,
        start: c_int,
        end: c_int,
        error: *mut *mut GError,
    ) -> c_int;
    fn atspi_editable_text_insert_text(
        object: *mut AtspiEditableText,
        position: c_int,
        text: *const c_char,
        length: c_int,
        error: *mut *mut GError,
    ) -> c_int;
}

impl From<&AtspiRect> for Bounds {
    fn from(r: &AtspiRect) -> Self {
        Self {
            x: r.x,
            y: r.y,
            width: r.width,
            height: r.height,
        }
    }
}

impl Accessible {
    fn from_accessible(pointer: *mut AtspiAccessible) -> Option<Self> {
        let object = Self::from_raw(pointer)?;
        unsafe {
            // Keep the default cache mask. Disabling it can cause a recursive
            // GetState call while libatspi handles the initial GetItems reply.
            // Invalidate this object so each scan reads current properties.
            atspi_accessible_clear_cache_single(object.as_ptr());
        }
        Some(object)
    }

    fn count(&self) -> i32 {
        unsafe { atspi_accessible_get_child_count(self.as_ptr(), ptr::null_mut()).clamp(0, 256) }
    }

    fn child(&self, index: i32) -> Option<Self> {
        Self::from_accessible(unsafe {
            atspi_accessible_get_child_at_index(self.as_ptr(), index, ptr::null_mut())
        })
    }

    fn process_id(&self) -> u32 {
        unsafe { atspi_accessible_get_process_id(self.as_ptr(), ptr::null_mut()) }
    }

    fn state(&self, state: AtspiState) -> bool {
        StateSet::from_raw(unsafe { atspi_accessible_get_state_set(self.as_ptr()) })
            .is_some_and(|set| set.contains(state))
    }

    fn name(&self) -> String {
        glib::take_string(
            unsafe { atspi_accessible_get_name(self.as_ptr(), ptr::null_mut()) },
            4096,
        )
    }

    fn role(&self) -> String {
        glib::take_string(
            unsafe { atspi_accessible_get_role_name(self.as_ptr(), ptr::null_mut()) },
            4096,
        )
    }

    fn component(&self) -> Option<Component> {
        Component::from_raw(unsafe { atspi_accessible_get_component_iface(self.as_ptr()) })
    }

    fn text(&self) -> Option<Text> {
        if self.role().contains("password") {
            return None;
        }
        Text::from_raw(unsafe { atspi_accessible_get_text_iface(self.as_ptr()) })
    }

    fn editable_text(&self) -> Option<EditableText> {
        EditableText::from_raw(unsafe { atspi_accessible_get_editable_text_iface(self.as_ptr()) })
    }

    fn bounds(&self) -> Bounds {
        self.component()
            .and_then(|c| c.extents())
            .unwrap_or_default()
    }
}

impl StateSet {
    fn contains(&self, state: AtspiState) -> bool {
        unsafe { atspi_state_set_contains(self.as_ptr(), state) != 0 }
    }
}

impl Component {
    fn extents(&self) -> Option<Bounds> {
        GBoxed::from_raw(unsafe {
            atspi_component_get_extents(self.as_ptr(), AtspiCoordType::Screen, ptr::null_mut())
        })
        .map(|r| Bounds::from(&*r))
    }

    fn grab_focus(&self) -> bool {
        unsafe { atspi_component_grab_focus(self.as_ptr(), ptr::null_mut()) != 0 }
    }
}

impl Text {
    fn caret_offset(&self) -> Option<i32> {
        let offset = unsafe { atspi_text_get_caret_offset(self.as_ptr(), ptr::null_mut()) };
        (offset >= 0).then_some(offset)
    }

    fn set_caret_offset(&self, offset: i32) -> bool {
        unsafe { atspi_text_set_caret_offset(self.as_ptr(), offset, ptr::null_mut()) != 0 }
    }

    fn character_extents(&self, offset: i32) -> Option<Bounds> {
        GBoxed::from_raw(unsafe {
            atspi_text_get_character_extents(
                self.as_ptr(),
                offset,
                AtspiCoordType::Screen,
                ptr::null_mut(),
            )
        })
        .map(|r| Bounds::from(&*r))
    }

    fn get_text(&self, start: i32, end: i32) -> String {
        glib::take_string(
            unsafe { atspi_text_get_text(self.as_ptr(), start, end, ptr::null_mut()) },
            4096,
        )
    }

    fn selection_range(&self) -> Option<(i32, i32)> {
        if unsafe { atspi_text_get_n_selections(self.as_ptr(), ptr::null_mut()) } <= 0 {
            return None;
        }
        let range =
            GBoxed::from_raw(unsafe { atspi_text_get_selection(self.as_ptr(), 0, ptr::null_mut()) })?;
        let (start, end) = (range.start_offset, range.end_offset);
        (start >= 0 && end > start).then_some((start, end))
    }
}

impl EditableText {
    fn delete_text(&self, start: i32, end: i32) -> bool {
        unsafe { atspi_editable_text_delete_text(self.as_ptr(), start, end, ptr::null_mut()) != 0 }
    }

    fn insert_text(&self, position: i32, text: &CStr, byte_len: i32) -> bool {
        unsafe {
            atspi_editable_text_insert_text(
                self.as_ptr(),
                position,
                text.as_ptr(),
                byte_len,
                ptr::null_mut(),
            ) != 0
        }
    }
}

fn desktop() -> Option<Accessible> {
    static INITIALIZED: OnceLock<bool> = OnceLock::new();
    if !*INITIALIZED.get_or_init(|| unsafe {
        atspi_set_timeout(100, 500);
        matches!(atspi_init(), 0 | 1)
    }) {
        return None;
    }
    Accessible::from_accessible(unsafe { atspi_get_desktop(0) })
}

fn active_frame() -> Option<(Accessible, String, u32, i32)> {
    let root = desktop()?;
    let deadline = Instant::now() + Duration::from_millis(350);
    for app_index in 0..root.count() {
        if Instant::now() >= deadline {
            break;
        }
        let Some(app) = root.child(app_index) else {
            continue;
        };
        for frame_index in 0..app.count() {
            if Instant::now() >= deadline {
                return None;
            }
            let Some(frame) = app.child(frame_index) else {
                continue;
            };
            if frame.state(AtspiState::Active) {
                return Some((frame, app.name(), app.process_id(), frame_index));
            }
        }
    }
    None
}

fn scan(root: Accessible, focused_only: bool) -> Vec<Accessible> {
    let deadline = Instant::now() + Duration::from_millis(350);
    let mut queue = VecDeque::from([(root, 0)]);
    let mut result = Vec::new();
    let mut visited = 0;
    while let Some((node, depth)) = queue.pop_front() {
        if visited >= 256 || Instant::now() >= deadline {
            break;
        }
        visited += 1;
        if focused_only && node.state(AtspiState::Focused) {
            return vec![node];
        }
        if depth < 24 {
            for index in 0..node
                .count()
                .min((256 - visited - queue.len().min(256 - visited)) as i32)
            {
                if Instant::now() >= deadline {
                    break;
                }
                if let Some(child) = node.child(index)
                    && child.state(AtspiState::Showing)
                {
                    queue.push_back((child, depth + 1));
                }
            }
        }
        if !focused_only {
            result.push(node);
        }
    }
    result
}

fn focused() -> Option<Accessible> {
    scan(active_frame()?.0, true).pop()
}

pub fn foreground() -> Option<AppInfo> {
    let _guard = LOCK.lock().ok()?;
    let (frame, app_name, pid, index) = active_frame()?;
    let process_name = std::fs::read_to_string(format!("/proc/{pid}/comm"))
        .map(|s| s.trim().to_owned())
        .unwrap_or_else(|_| app_name.clone());
    Some(AppInfo {
        app_name,
        process_name,
        window_title: frame.name(),
        hwnd: format!("atspi:{pid}:{index}"),
        process_id: pid,
        bounds: frame.bounds(),
    })
}

pub fn caret() -> Option<Bounds> {
    let _guard = LOCK.lock().ok()?;
    let text = focused()?.text()?;
    let offset = text.caret_offset()?;
    text.character_extents(offset).filter(|r| r.height > 0)
}

pub fn selection() -> Option<String> {
    let _guard = LOCK.lock().ok()?;
    let text = focused()?.text()?;
    let (start, end) = text.selection_range()?;
    Some(text.get_text(start, end.min(start + 4096)))
}

pub fn elements() -> Vec<A11yElement> {
    let Ok(_guard) = LOCK.lock() else {
        return Vec::new();
    };
    let Some((frame, _, _, _)) = active_frame() else {
        return Vec::new();
    };
    scan(frame, false)
        .into_iter()
        .take(128)
        .map(|node| {
            let value = node
                .text()
                .map(|text| text.get_text(0, 1024))
                .unwrap_or_default();
            A11yElement {
                role: node.role(),
                name: node.name(),
                automation_id: String::new(),
                value,
                bounds: node.bounds(),
            }
        })
        .collect()
}

pub fn focus(handle: &str) -> bool {
    let Ok(_guard) = LOCK.lock() else {
        return false;
    };
    let parts: Vec<_> = handle.split(':').collect();
    if parts.len() != 3 {
        return false;
    }
    let (Ok(pid), Ok(index)) = (parts[1].parse::<u32>(), parts[2].parse::<i32>()) else {
        return false;
    };
    if index < 0 {
        return false;
    }
    let Some(root) = desktop() else {
        return false;
    };
    for i in 0..root.count() {
        let Some(app) = root.child(i) else {
            continue;
        };
        if app.process_id() != pid {
            continue;
        }
        let Some(frame) = app.child(index) else {
            return false;
        };
        if frame.state(AtspiState::Active) {
            return true;
        }
        return frame.component().is_some_and(|c| c.grab_focus());
    }
    false
}

pub fn insert(value: &str) -> bool {
    let Ok(_guard) = LOCK.lock() else {
        return false;
    };
    let Some(node) = focused() else {
        return false;
    };
    let (Some(text), Some(edit)) = (node.text(), node.editable_text()) else {
        return false;
    };
    let Ok(value_c) = CString::new(value) else {
        return false;
    };
    let Ok(byte_len) = i32::try_from(value.len()) else {
        return false;
    };
    let Some(mut position) = text.caret_offset() else {
        return false;
    };
    if let Some((start, end)) = text.selection_range() {
        if !edit.delete_text(start, end) {
            return false;
        }
        position = start;
    }
    let inserted = edit.insert_text(position, &value_c, byte_len);
    if inserted {
        text.set_caret_offset(position + value.chars().count() as i32);
    }
    inserted
}
