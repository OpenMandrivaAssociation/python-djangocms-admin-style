%define module djangocms-admin-style
%define oname djangocms_admin_style

Name:		python-djangocms-admin-style
Version:	3.3.1
Release:	2
Source0:	https://files.pythonhosted.org/packages/source/d/%{module}/%{module}-%{version}.tar.gz#/%{name}-%{version}.tar.gz
Summary:	A Django Theme tailored to the needs of django CMS
URL:		https://pypi.org/project/djangocms-admin-style/
License:	BSD-3-Clause
Group:		Development/Python
BuildSystem:	python
BuildArch:	noarch
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)

%description
A Django Theme tailored to the needs of django CMS which
adds pretty CSS styles for the django CMS admin interface.

%prep
%autosetup -n %{module}-%{version} -p1
# Remove bundled egg-info
rm -rf %{oname}.egg-info

%files
%doc README.rst
%license LICENSE
%{python_sitelib}/%{oname}
%{python_sitelib}/%{oname}-%{version}.dist-info
