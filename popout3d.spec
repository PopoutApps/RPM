Name:           popout3d
Version:        1.7.01
Release:        1%{?dist}
Summary:        Pop-out 3D image viewer
License:        GPL-3.0-or-later
URL:            https://github.com/PopoutApps/popout3d
Source0:        %{url}/archive/v%{version}/popout3d-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  python3-devel
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  gettext

Requires:       hugin-base
Requires:       python3-gobject
Requires:       python3-pillow
Requires:       hicolor-icon-theme

%description
Popout3D lets you create stereoscopic images from ordinary photographs.

%prep
%autosetup -n popout3d-%{version}

%build
%meson
%meson_build

%install
%meson_install
%find_lang popout3d

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/com.github.PopoutApps.popout3d.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/com.github.PopoutApps.popout3d.metainfo.xml

%files -f popout3d.lang
%license LICENSE
%doc README.md
%{_bindir}/popout3d
%{_datadir}/popout3d/
%{_datadir}/applications/com.github.PopoutApps.popout3d.desktop
%{_datadir}/metainfo/com.github.PopoutApps.popout3d.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/com.github.PopoutApps.popout3d.png

%changelog
* Tue Dec 15 2026 Chris <popout.apps@yahoo.com> - 1.7.01-1
- Update to 1.7.01

* Tue Dec 01 2026 Chris <popout.apps@yahoo.com> - 1.7.00-1
- Update to 1.7.00

* Fri Mar 06 2026 Chris <popout.apps@yahoo.com> - 1.6.47-1
- Update to 1.6.47

* Sun Feb 08 2026 Chris <popout.apps@yahoo.com> - 1.6.45-1
- Initial RPM packaging
