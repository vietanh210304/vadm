//! Metered connections (#2577, #2486): checks whether the internet connection is metered so
//! automatic helper updates wait on a metered connection unless allowed.
//!
//! The system tells: Windows by the internet connection's cost (anything but unrestricted is
//! metered, `win32::network_state`); Linux by NetworkManager's `Metered` (yes, or guessed yes;
//! without NetworkManager nothing is metered, `unix::network_state`). macOS: not told (see
//! [`system`]).

/// The connection as the system describes it.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct NetState {
    /// Metered (mobile data, a hotspot, a Wi-Fi marked metered).
    pub metered: bool,
    /// Its name (a Wi-Fi's, a connection profile's; "" when not told).
    #[cfg_attr(not(any(windows, target_os = "linux")), allow(dead_code))]
    pub network: String,
}

/// What tells whether the connection is metered: the system ([`System`]), or a test's own.
pub trait Probe: Send + Sync + 'static {
    /// None: the system can't tell (no connection, no service that knows).
    fn read(&self) -> Option<NetState>;
}

/// The system's answer ([`system`]).
pub struct System;

impl Probe for System {
    fn read(&self) -> Option<NetState> {
        lab().unwrap_or_else(system)
    }
}

/// Off-screen test runs only (MDM_OFFSCREEN): MDM_LAB_METERED names a file whose first
/// character says the connection is metered ("1") or not (anything else), read at each look,
/// so a test turns a metered connection on and off without touching the system's network.
fn lab() -> Option<Option<NetState>> {
    if !crate::offscreen() {
        return None;
    }
    let file = std::env::var_os("MDM_LAB_METERED")?;
    let metered = std::fs::read_to_string(file).is_ok_and(|s| s.starts_with('1'));
    Some(Some(NetState {
        metered,
        network: "lab".into(),
    }))
}

/// The system's answer: None when it can't tell.
pub fn system() -> Option<NetState> {
    #[cfg(windows)]
    {
        crate::win32::network_state()
    }
    #[cfg(target_os = "linux")]
    {
        crate::unix::network_state()
    }
    // macOS tells whether a path is "expensive" (a phone's hotspot) or "constrained" (Low Data
    // Mode) only through Network.framework's NWPathMonitor, a C API with blocks and no Rust
    // binding among MDM's: not told, so nothing counts as metered there.
    #[cfg(not(any(windows, target_os = "linux")))]
    {
        None
    }
}
