%global debug_package %{nil}

Name:		jelly
Version:	3.5.0
Release:        1
Summary:	Explore and stream Jellyfin via cli
Group:		Video/Players
License:	0BSD
URL:		https://github.com/AzureHound/jelly
Source0:	https://github.com/AzureHound/jelly/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

Requires:	chafa
Requires:	curl
Requires:	fzf
Requires:	jq
Requires:	mpv
Requires:	socat

%description
Explore and stream Jellyfin via cli.

%prep
%autosetup

%install
sed -i "s|#!/usr/bin/env bash|#!/bin/sh|g" src/jelly
mkdir -p %{buildroot}/%{_bindir}
install -Dm755 src/%{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

