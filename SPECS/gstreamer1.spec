%global majorminor      1.0
%global _glib2          2.32.0
%global _libxml2        2.4.0
%global _gobject_introspection  1.31.1

%bcond_with     unwind
%bcond_with     32bit

Name:           gstreamer1
Version:        1.28.0
Release:        1%{?dist}
Summary:        GStreamer streaming media framework runtime
Summary(ru):    Рантайм фреймворка потокового мультимедиа GStreamer

License:        LGPL-2.1-or-later
URL:            https://gstreamer.freedesktop.org/
Source0:        https://gstreamer.freedesktop.org/src/gstreamer/gstreamer-%{version}.tar.xz
Source1:        gstreamer1.prov
Source2:        gstreamer1.attr

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Patch0001:      https://src.fedoraproject.org/rpms/gstreamer1/raw/rawhide/f/0001-gst-inspect-add-mode-to-output-RPM-requires-format.patch

BuildRequires:  gcc
BuildRequires:  meson >= 0.48.0
BuildRequires:  ninja-build
BuildRequires:  pkgconfig

BuildRequires:  glib2-devel >= %{_glib2}
BuildRequires:  gobject-introspection-devel >= %{_gobject_introspection}
BuildRequires:  libxml2-devel >= %{_libxml2}

BuildRequires:  bison
BuildRequires:  check-devel
BuildRequires:  flex
BuildRequires:  gettext
BuildRequires:  libcap-devel
BuildRequires:  rust

%if %{with unwind}
BuildRequires:  elfutils-devel
BuildRequires:  libunwind-devel
%endif

%description
GStreamer is a streaming media framework, based on graphs of filters which
operate on media data. Applications using this library can do anything from
real-time sound processing to playing videos, and just about anything else
media-related. Its plugin-based architecture means that new data types or
processing capabilities can be added simply by installing new plugins.

%description -l ru
GStreamer — мультимедийный фреймворк потоковой обработки данных, основанный на
графах фильтров. Приложения могут выполнять обработку звука в реальном времени,
воспроизведение видео и другие мультимедийные задачи. Плагинная архитектура
позволяет добавлять новые форматы и возможности обработчиками, устанавливая
дополнительные плагины.

%package        devel
Summary:        Development files for GStreamer
Summary(ru):    Файлы для разработки GStreamer
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       glib2-devel%{?_isa} >= %{_glib2}
Requires:       libxml2-devel%{?_isa} >= %{_libxml2}
Requires:       check-devel
Conflicts:      gstreamer1-plugins-bad-free-devel < 1.13

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки
приложений, использующих %{name}.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q -n gstreamer-%{version}
%patch -P 0001 -p3 -b .rpm-provides

%build
%meson \
    --wrap-mode=nodownload \
    -Dpackage-name='NiceOS GStreamer package' \
    -Dpackage-origin='https://niceos.ru' \
    -Dtests=disabled \
    -Dexamples=disabled \
    -Dptp-helper-permissions=capabilities \
    -Ddbghelp=disabled \
    -Ddoc=disabled \
%if %{with unwind}
    -Dlibunwind=enabled \
    -Dlibdw=enabled \
%else
    -Dlibunwind=disabled \
    -Dlibdw=disabled \
%endif
    %{nil}

%meson_build

%if %{with 32bit}
%meson32 \
    --wrap-mode=nodownload \
    -Dpackage-name='NiceOS GStreamer package' \
    -Dpackage-origin='https://niceos.ru' \
    -Dtests=disabled \
    -Dexamples=disabled \
    -Dptp-helper-permissions=capabilities \
    -Ddbghelp=disabled \
    -Ddoc=disabled \
%if %{with unwind}
    -Dlibunwind=enabled \
    -Dlibdw=enabled \
%else
    -Dlibunwind=disabled \
    -Dlibdw=disabled \
%endif
    %{nil}
%meson32_build
%endif

%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif
%find_lang gstreamer-%{majorminor}

install -Dpm 0755 %{SOURCE1} %{buildroot}%{_rpmconfigdir}/gstreamer1.prov
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_rpmconfigdir}/fileattrs/gstreamer1.attr

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f gstreamer-%{majorminor}.lang
%license COPYING
%doc NEWS README.md README.static-linking RELEASE

%{_libdir}/libgstreamer-%{majorminor}.so.*
%{_libdir}/libgstbase-%{majorminor}.so.*
%{_libdir}/libgstcheck-%{majorminor}.so.*
%{_libdir}/libgstcontroller-%{majorminor}.so.*
%{_libdir}/libgstnet-%{majorminor}.so.*

%dir %{_libexecdir}/gstreamer-%{majorminor}/
%{_libexecdir}/gstreamer-%{majorminor}/gst-completion-helper
%{_libexecdir}/gstreamer-%{majorminor}/gst-hotdoc-plugins-scanner
%{_libexecdir}/gstreamer-%{majorminor}/gst-plugins-doc-cache-generator
%{_libexecdir}/gstreamer-%{majorminor}/gst-plugin-scanner
%caps(cap_net_bind_service,cap_net_admin,cap_sys_nice=ep) %{_libexecdir}/gstreamer-%{majorminor}/gst-ptp-helper

%dir %{_libdir}/gstreamer-%{majorminor}
%{_libdir}/gstreamer-%{majorminor}/libgstcoreelements.so
%{_libdir}/gstreamer-%{majorminor}/libgstcoretracers.so

%{_libdir}/girepository-1.0/Gst-%{majorminor}.typelib
%{_libdir}/girepository-1.0/GstBase-%{majorminor}.typelib
%{_libdir}/girepository-1.0/GstCheck-%{majorminor}.typelib
%{_libdir}/girepository-1.0/GstController-%{majorminor}.typelib
%{_libdir}/girepository-1.0/GstNet-%{majorminor}.typelib

%{_bindir}/gst-inspect-%{majorminor}
%{_bindir}/gst-launch-%{majorminor}
%{_bindir}/gst-stats-%{majorminor}
%{_bindir}/gst-typefind-%{majorminor}

%{_rpmconfigdir}/gstreamer1.prov
%{_rpmconfigdir}/fileattrs/gstreamer1.attr

%doc %{_mandir}/man1/gst-inspect-%{majorminor}.*
%doc %{_mandir}/man1/gst-launch-%{majorminor}.*
%doc %{_mandir}/man1/gst-stats-%{majorminor}.*
%doc %{_mandir}/man1/gst-typefind-%{majorminor}.*

%{_datadir}/bash-completion/completions/gst-inspect-1.0
%{_datadir}/bash-completion/completions/gst-launch-1.0
%{_datadir}/bash-completion/helpers/gst

%files -n %{name}-devel
%dir %{_includedir}/gstreamer-%{majorminor}
%dir %{_includedir}/gstreamer-%{majorminor}/gst
%dir %{_includedir}/gstreamer-%{majorminor}/gst/base
%dir %{_includedir}/gstreamer-%{majorminor}/gst/check
%dir %{_includedir}/gstreamer-%{majorminor}/gst/controller
%dir %{_includedir}/gstreamer-%{majorminor}/gst/net
%{_includedir}/gstreamer-%{majorminor}/gst/*.h
%{_includedir}/gstreamer-%{majorminor}/gst/base/*.h
%{_includedir}/gstreamer-%{majorminor}/gst/check/*.h
%{_includedir}/gstreamer-%{majorminor}/gst/controller/*.h
%{_includedir}/gstreamer-%{majorminor}/gst/net/*.h

%{_libdir}/libgstreamer-%{majorminor}.so
%{_libdir}/libgstbase-%{majorminor}.so
%{_libdir}/libgstcheck-%{majorminor}.so
%{_libdir}/libgstcontroller-%{majorminor}.so
%{_libdir}/libgstnet-%{majorminor}.so

%{_datadir}/gir-1.0/Gst-%{majorminor}.gir
%{_datadir}/gir-1.0/GstBase-%{majorminor}.gir
%{_datadir}/gir-1.0/GstCheck-%{majorminor}.gir
%{_datadir}/gir-1.0/GstController-%{majorminor}.gir
%{_datadir}/gir-1.0/GstNet-%{majorminor}.gir

%{_datadir}/aclocal/gst-element-check-%{majorminor}.m4

%dir %{_datadir}/gstreamer-%{majorminor}/gdb
%{_datadir}/gstreamer-%{majorminor}/gdb/
%{_datadir}/gdb/auto-load/

%{_libdir}/pkgconfig/gstreamer-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-base-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-check-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-controller-%{majorminor}.pc
%{_libdir}/pkgconfig/gstreamer-net-%{majorminor}.pc

%{_datadir}/cmake/FindGStreamer.cmake

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.28.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
