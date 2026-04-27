%bcond_with tests

Name:           python3-routes
Version:        2.5.1
Release:        1%{?dist}
Summary:        Routing recognition and generation tools
Summary(ru):    Инструменты маршрутизации и генерации URL

License:        MIT
URL:            https://github.com/bbangert/routes
Source0:        https://pypi.io/packages/source/R/Routes/Routes-%{version}.tar.gz
Patch0:         0001-switch-from-nose-to-pytest.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-repoze-lru
BuildRequires:  python3-setuptools
BuildRequires:  python3-six
BuildRequires:  python3-webob

%if %{with tests}
BuildRequires:  python3-pytest
BuildRequires:  python3-webtest
%endif

Requires:       python3-repoze-lru
Requires:       python3-six
Requires:       python3-webob

%description
Routes is a Python re-implementation of the Rails routes system for mapping URLs
to controllers/actions and generating URLs. It helps create concise, RESTful
URLs.

%description -l ru
Routes — реализация системы маршрутов Rails на Python для сопоставления URL с
обработчиками (контроллер/действие) и генерации URL. Помогает делать лаконичные
REST-совместимые URL.

%prep
%autosetup -p1 -n Routes-%{version}

%build
%py3_build

%install
%py3_install

%if %{with tests}
%check
PYTHONPATH=%{_builddir}/Routes-%{version} python3 -m pytest
%endif

%files
%license LICENSE.txt
%doc README.rst CHANGELOG.rst docs
%{python3_sitelib}/*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.5.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
