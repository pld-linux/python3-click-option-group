#
# Conditional build:
%bcond_without	tests	# unit tests

%define		module	click_option_group
Summary:	Option groups missing in Click
Summary(pl.UTF-8):	Grupy opcji brakujące w Click
Name:		python3-click-option-group
Version:	0.5.9
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/click-option-group/
Source0:	https://files.pythonhosted.org/packages/source/c/click-option-group/%{module}-%{version}.tar.gz
# Source0-md5:	93038ab84615f17f80f6aedcdfcd02ad
URL:		https://github.com/click-contrib/click-option-group
BuildRequires:	python3-build
BuildRequires:	python3-hatch-vcs
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.7
%if %{with tests}
BuildRequires:	python3-click >= 7.0
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-click >= 7.0
Requires:	python3-modules >= 1:3.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Click-option-group is a Click extension that provides option groups
missing in Click.

%description -l pl.UTF-8
Click-option-group to rozszerzenie Click udostępniające grupy opcji
brakujące w Click.

%prep
%setup -q -n %{module}-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md CHANGELOG.md
%{py3_sitescriptdir}/click_option_group
%{py3_sitescriptdir}/click_option_group-%{version}.dist-info
