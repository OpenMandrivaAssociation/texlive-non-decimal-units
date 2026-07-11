%global tl_name non-decimal-units
%global tl_revision 76924

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Display and manipulate historical non-decimal units
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/non-decimal-units
License:	cc-by-sa-4
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/non-decimal-units.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/non-decimal-units.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Many historical unit systems were non-decimal. For example, the Danish
rigsdaler -- where 1 rigsdaler consists of 6 mark, each again consisting
of 16 skilling for a total of 96 skilling per rigsdaler -- was used from
1625 to 1875, when currency was decimalised to the current system of 1
krone = 100 ore. Units for such measures as length, area, weight, and so
on were also often non-decimal, and in fact remain so in the few places
of the world that have not made the change to the metric system. The
non-decimal numbers were chosen due to their larger number of division
factors, which simplified mental arithmetic, eg. when sharing an amount
of money or dividing goods. This package enables creation and
configuration of such units to facilitate their presentation in textual
and tabular contexts, as well as simple arithmetic.

