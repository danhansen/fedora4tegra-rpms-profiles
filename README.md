# Tegra installation profiles

The `tegra-profiles` source RPM produces four installation profiles for
Jetson Xavier. Choose one binary package from the table below. The lab
entry replaces `tegra-xavier-poc` and provides that name for existing
dependencies. New builds and scripts should use `tegra-xavier-lab`.

Each profile selects a matched kernel ABI and precompiled modules through
RPM dependencies. The lab profile also includes kernel development files
and akmods. This independent port has no official Fedora or NVIDIA status.

## Boot kernel source policy

Installing the boot package (including via compute, devel or the full stack)
opts into a DNF5 distribution override. Standard fedora, updates and
updates-testing repositories remain enabled for userspace, including
kernel-headers. Use a maintained Tegra repository for kernel fixes.
A failed or skipped Tegra mirror must be reported even if DNF can still
update other packages. Remove the policy only after arranging an alternative
boot and update path. An administrator can mask it with an empty file named
`60-tegra-kernels.repo` in `/etc/dnf/repos.override.d/`.

An override is read on the next DNF5 invocation. Use a complete, pinned
snapshot and request the whole boot profile in the initial transaction.
Check its resolved packages first. Other repository IDs and package
managers, explicit overrides, earlier transactions and existing boot entries
are outside this policy. Keep a tested fallback and independent boot gates.
Inspect any existing site excludes before rollout.

## Package selection

The spec's candidate_kernel selects both the main kmod and the independent
ACTMON kmod. The kernel RPM build must confirm this ABI. Missing
dependencies should fail a DNF/KIWI transaction,
not cause installation of a different kernel or filesystem-copy workaround.

## Choose one entry package

Each row includes the row above it. These packages assume a complete local
repository including all required NVIDIA inputs and Fedora repositories.

| Install | Adds |
|---|---|
| tegra-xavier-boot | Matched kernel, board, prebuilt kmods, Fedora media firmware, private device firmware and automatic fan control |
| tegra-xavier-compute | L4T compute libraries |
| tegra-xavier-devel | CUDA development toolkit |
| tegra-xavier-lab | Kernel development and akmods, lab tests and reference model |

Boot is a dependency profile for the image composer. It does not by itself
provide a configured boot entry, login or supported installation.
All four profiles include the NVIDIA fan daemon through tegra-platform-management
0.1-12 or later. Fresh installs enable tegra-fan.service. Upgrades preserve
the existing enablement. Power-mode changes and maximum fan remain opt-in.
Verify cooling and recovery on the target before deploying.
No SSH keys/usernames, boot-order changes, DT personalization or flashing are
embedded here. Use KIWI or optional cloud-init for setup and the board boot
integration for the DT/kernel/initramfs handoff. Installing this metapackage
does not establish hardware acceptance or production security.
