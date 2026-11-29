%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: memcached_exporter
Version: 0.18.0
Release: 2%{?dist}
Summary: Prometheus exporter for Memcached metrics
License: ASL 2.0
URL:     https://github.com/prometheus/memcached_exporter

Source0: https://github.com/prometheus/memcached_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
The memcached exporter exports metrics from a memcached server for consumption by Prometheus.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.18.0-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.18.0-1
- Update to 0.18.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [FEATURE] Export get_expired, get_flushed, extstore get and recache, unfetched,
  evicted_active, and slab rebalancer stats #347
* Fri Sep 04 2026 Ivan Garcia <igarcia@cloudox.org> - 0.17.0-1
- Update to 0.17.0
* Mon Apr 13 2026 Ivan Garcia <igarcia@cloudox.org> - 0.16.0-1
- Initial packaging for the 0.16.0 branch
