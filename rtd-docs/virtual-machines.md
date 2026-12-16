# Why virtual machines fail on LockDown Browser 2.1.6.2

Current Respondus LockDown Browser builds (`2.1.6.2`) block Parallels Desktop, VMware Fusion/Workstation, VirtualBox, and QEMU on startup by inspecting:

- SMBIOS and ACPI hardware tables plus virtual PCI vendor IDs
- CPUID hypervisor feature bits on x86_64 Windows hosts
- Guest tools services (`prl_tools`, `vmtoolsd`, `VBoxService`) and shared clipboard hooks
- USB webcam passthrough stability during Respondus Monitor environment checks

## Native OS alternative

Instead of running a virtual machine, LDBypass operates natively on the host operating system using capture-excluded desktop compositors (macOS WindowServer / ScreenCaptureKit exclusion on macOS 14+ and Windows DWM `SetWindowDisplayAffinity` on Windows 10/11).

Run the MIT diagnostic script (`check_ldb.py`) from [sourceforge.net/projects/lockdown-browser-bypass](https://sourceforge.net/projects/lockdown-browser-bypass/) or test the native build with the 24-hour free trial at [ldbypass.com/download](https://ldbypass.com/download).
