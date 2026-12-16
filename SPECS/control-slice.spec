%global package_speccommit b2a7f590ece29eb64315ee5a08e964741e7af3c8
%global package_srccommit v2.2.0
Summary: XenServer Control Slice
Name: control-slice
Version: 2.2.0
Release: 1%{?xsrel}%{?dist}
License: GPL2
Group: Administration/System
Source0: control-slice-2.2.0.tar.gz
BuildArch: noarch
BuildRoot: %{_tmppath}/%{name}-%{version}-%{release}-buildroot
Requires: libcgroup libcgroup-tools

%description
Control Path slice separating control path daemons to the separate cpu control group

%prep
%autosetup -p1
%build
%install
rm -rf $RPM_BUILD_ROOT
make install DESTDIR=$RPM_BUILD_ROOT

# Reloads the daemons' configuration files
%post
systemctl daemon-reload >/dev/null 2>&1 || :

systemctl enable vm-tapdisk.slice >/dev/null 2>&1

%files
%defattr(-,root,root)
%{_sysconfdir}/systemd/system/control.slice
%{_sysconfdir}/systemd/system/vm.slice
%{_sysconfdir}/systemd/system/vm-tapdisk.slice
%{_sysconfdir}/systemd/system/*.service.d/slice.conf
%{_sysconfdir}/xensource/bugtool/control-slice.xml
%{_sysconfdir}/xensource/bugtool/control-slice/stuff.xml
/opt/xensource/libexec/systemd_slice_pids

%changelog
* Tue Nov 11 2025 Chunjie Zhu <chunjie.zhu@citrix.com> - 2.2.0-1
- CA-405215: Update to cgroup-v2 for tapdisk slice

* Thu Dec 19 2024 Stephen Cheng <stephen.cheng@cloud.com> - 2.0.0-1
- CP-50699: Move vm.slice here from xenserver-release for xs9
- CA-401779: Remove setting of NO_RT_RUNTIME_SHARE
- CA-392725: Update to cgroup-v2 and remove control-slice-rt service

* Wed Apr 17 2024 Deli Zhang <deli.zhang@cloud.com> - 1.3.0-2
- CP-46074 correct BuildArch to noarch

* Tue Dec 14 2021 Edwin Török <edvin.torok@citrix.com> - 1.3.0-1
- CP-38750: fix typo in xapi-storage-script.service
- CP-38750: whitelist more control-plane services

* Fri Dec 18 2020 Edwin Török <edvin.torok@citrix.com> - 1.2.1-2
- Imported into Koji

* Tue Feb 19 2019 Edwin Török <edvin.torok@citrix.com> - 1.2.1-1
- CA-301997: A realtime process should not be able to use 100% of a CPU (fixup)

* Mon Feb 18 2019 Edwin Török <edvin.torok@citrix.com> - 1.2.0-1
- CA-301997: A realtime process should not be able to use 100% of a CPU

* Fri Mar 02 2018 Edwin Török <edvin.torok@citrix.com> - v1.1.0-1
- Add sbd and xapi-clusterd to control-slice
- Add qemuback to service whitelist
- CP-24885: Add infrastructure to let services depend ability to set RT priority
- CP-24885: Enable sbd to assume RT priority

* Thu Jan 12 2017 Jonathan Davies <jonathan.davies@citrix.com> - 1.0.0-5
- CA-225067: No longer modify cgrules.conf
