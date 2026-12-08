// VADM's icon and version info in the program (Explorer, the taskbar, Task Manager, its Properties),
// as the app's (crates/app/build.rs): the app's icon, from its folder.
const ICON: &str = "../app/assets/icons/app/vadm.ico";

fn main() {
    #[cfg(windows)]
    if std::env::var("CARGO_CFG_TARGET_OS").as_deref() == Ok("windows") {
        println!("cargo:rerun-if-changed={ICON}");
        let mut res = winresource::WindowsResource::new();
        res.set_icon(ICON)
            .set("ProductName", "VADM")
            .set("FileDescription", "VADM browser connection")
            .set("CompanyName", "VADM")
            .set(
                "LegalCopyright",
                "Copyright (C) 2026 Ahmed Nefzaoui & VADM contributors. GPL-3.0-or-later.",
            );
        if let Err(e) = res.compile() {
            println!("cargo:warning=exe icon not embedded: {e}");
        }
    }
    #[cfg(not(windows))]
    let _ = ICON;
}
