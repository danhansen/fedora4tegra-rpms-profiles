%global candidate_kernel 7.3.8-300.9.tegra.64k.va48.fc45.aarch64

Name: tegra-profiles
Version: 45.1
Release: 18%{?dist}
Summary: Matched installation profiles for Fedora on Tegra
License: GPL-2.0-only
BuildArch: noarch
Source0: README.md
Source1: COPYING
Source2: 60-tegra-kernels.repo

%description
Board family installation profiles for the Fedora Tegra package set.
Select one entry package for the intended target and workload.

%package -n tegra-xavier-lab
Summary: Xavier compute, development, management and validation tools
Provides: tegra-xavier-poc = %{version}-%{release}
Obsoletes: tegra-xavier-poc < 45.1-13
Requires: tegra-xavier-devel = %{version}-%{release}
Requires: kernel-devel-uname-r = %{candidate_kernel}
# akmods also pulls kernel-devel-matched. Pin its EVR so a higher-priority
# older repository cannot add another kernel. Drop only the final .arch.
Requires: kernel-devel-matched = %{gsub %{candidate_kernel} ^(.+)[.][^.]+$ %%1}
Requires: akmod-tegra >= 36.5-3.14
Requires: akmod-tegra-actmon >= 36.0-5
Requires: tegra-cuda-tests >= 0.1-6
Requires: tegra-platform-tests >= 0.1-5
Requires: tegra-llama-reference >= 6000
Requires: smollm2-360m-instruct-f16 >= 0

%description -n tegra-xavier-lab
Complete lab environment for headless Jetson Xavier. Exact
kernel-uname dependencies prevent silently substituting the running host kernel
or stock Fedora kernel-devel. Installation does not flash firmware, change boot
order, personalize the device tree or select a power mode.

%package -n tegra-xavier-boot
Summary: Matched headless Xavier kernel, DTBs, prebuilt drivers and device firmware
Requires: kernel-core-uname-r = %{candidate_kernel}
Requires: kernel-modules-uname-r = %{candidate_kernel}
Requires: kernel-modules-extra-uname-r = %{candidate_kernel}
Requires: kmod-tegra-%{candidate_kernel} >= 36.5-3.14
Requires: tegra-kmod-common >= 36.5-3.14
Requires: kmod-tegra-actmon-%{candidate_kernel} >= 36.0-5
Requires: tegra-board >= 0.1-19
Requires: tegra-firmware >= 35.6.2-4
Requires: tegra-platform-management >= 0.1-12
Requires: tegra-platform-vendor >= 35.7.0-3
# The private Xavier package contains GV11B and XUSB. Fedora supplies
# tegra194/{nvdec,nvenc,nvjpg,vic}.bin, even on a minimal installation.
Requires: linux-firmware

%description -n tegra-xavier-boot
Boot and device support for a separately prepared headless image.
A compatible UEFI, boot entry and deployment-specific DT are required.
This package disables stock boot kernel updates from Fedora's standard
repositories in DNF5. Use only with a maintained Xavier kernel repository.

%package -n tegra-xavier-compute
Summary: Xavier boot stack and CUDA driver runtime
Requires: tegra-xavier-boot = %{version}-%{release}
Requires: tegra-l4t-compute >= 36.5.2-2

%description -n tegra-xavier-compute
Add the pinned compute libraries to the matched boot stack.

%package -n tegra-xavier-devel
Summary: Xavier compute stack and CUDA development tools
Requires: tegra-xavier-compute = %{version}-%{release}
Requires: tegra-cuda-toolkit >= 12.6.68-3

%description -n tegra-xavier-devel
Add the CUDA toolkit to the matching compute runtime.

%prep
%setup -q -T -c
cp %{SOURCE0} README.md
cp %{SOURCE1} COPYING

%build
# Metapackage only; DNF resolves the normal RPM dependencies.

%install
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_datadir}/dnf5/repos.override.d/60-tegra-kernels.repo

%files -n tegra-xavier-lab
%license COPYING
%doc README.md

%files -n tegra-xavier-boot
%{_datadir}/dnf5/repos.override.d/60-tegra-kernels.repo
%license COPYING
%doc README.md

%files -n tegra-xavier-compute
%license COPYING
%doc README.md

%files -n tegra-xavier-devel
%license COPYING
%doc README.md

%changelog
* Mon Dec 21 2026 Tegra maintainers - 45.1-18
- Select the 64 KiB VA48 kernel and matched CVSRAM-capable drivers and DTBs.

* Sun Dec 20 2026 Tegra maintainers - 45.1-17
- Provide board-specific automatic cooling in every Xavier profile.

* Fri Dec 18 2026 Tegra maintainers - 45.1-16
- Require the matching Xavier PVA submit adapter in both kmod and akmod.

* Fri Dec 18 2026 Tegra maintainers - 45.1-15
- Coordinate DLA, PVA, device firmware, board trees and cuDLA.

* Fri Dec 18 2026 Tegra maintainers - 45.1-14
- Require the coordinated R36 drivers with the Tegra nv-p2p provider

* Wed Dec 16 2026 Tegra maintainers - 45.1-13
- Select the Tegra VA39 kernel and renamed providers for the four Xavier profiles

* Tue Dec 15 2026 Xavier maintainers - 45.1-12
- Select 7.3.8 xavier7va39 and the matching R36 drivers and MC ACTMON
- Align the installation profiles with the new runtime and test packages

* Tue Dec 15 2026 Xavier Maintainers <builder@xavier.invalid> - 45.1-11
- Keep stock kernel updates out of DNF5 when the Xavier channel is unavailable
- Require explicit board refreshes so a fallback UKI survives the transaction

* Tue Dec 15 2026 Xavier Maintainers <builder@xavier.invalid> - 45.1-10
- Offer boot, compute and developer subsets alongside the complete test stack
- Require the reviewed module and board floors and Fedora media firmware

* Tue Dec 15 2026 Xavier Maintainers <builder@xavier.invalid> - 45.1-9
- Require the 7.3.8 VA39 candidate and matching media ACTMON drivers and DTBs

* Mon Dec 14 2026 Xavier Maintainers <builder@xavier.invalid> - 45.1-8
- Select the Xavier kernel with local UKI removal on kernel erase

* Mon Dec 14 2026 Xavier Maintainers <builder@xavier.invalid> - 45.1-7
- Require matching ACTMON and coordinated VA39 packages for NX and AGX

* Mon Nov 09 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-6
- Require the cold-network-root-aware bounded CUDA enumeration runner

* Mon Nov 09 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-5
- Require the corrected CCF clock-cap provider and read-only access diagnostic

* Mon Nov 09 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-4
- Select the fuse-visibility kernel and opt-in native-layout management runtime
- Preserve explicit policy activation and the matched native akmods path

* Mon Nov 09 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-3
- Require corrected native GPU discovery and fio parser-validated test packages

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-2
- Select the RPM-owned Ethernet acceptance runner and independent result audit

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 45.1-1
- Select the matched kernel, external drivers, CUDA, tests and inference assets
