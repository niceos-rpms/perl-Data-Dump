Name:           perl-Data-Dump
Version:        1.25
Release:        1%{?dist}
Summary:        Pretty-print Perl data structures for debugging
Summary(ru):    Удобочитаемый вывод структур данных Perl для отладки
License:        Artistic-1.0-Perl
URL:            https://www.cpan.org/authors/id/G/GA/GARU/
Source0:        https://www.cpan.org/authors/id/G/GA/GARU/Data-Dump-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
Data::Dump is a Perl module for dumping data structures in a readable way. It is
useful for debugging and logging, making it easier to inspect complex nested data.

%description -l ru
Data::Dump — модуль Perl для вывода структур данных в удобочитаемом формате. Он
полезен для отладки и логирования, позволяя легко просматривать сложные и вложенные
структуры данных.

%prep
%setup -q -n Data-Dump-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

# RU: Чистим мусор Perl/MakeMaker, чтобы он не попал в пакет.
# EN: Clean up Perl/MakeMaker cruft so it does not get packaged.
%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.25-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
