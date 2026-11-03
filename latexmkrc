# Prepare both xr auxiliary files before latexmk compiles the selected root.
# Direct TeX commands avoid recursive latexmk calls across the two documents.
my @lift_reference_passes = (
    ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
    ['bibtex', 'main'],
    ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
    ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'supplement.tex'],
    ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
    ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'supplement.tex'],
);
for my $command (@lift_reference_passes) {
    my $status = system { $command->[0] } @$command;
    die "LIFT: reference preparation failed (@$command), status=$status\n"
        if $status != 0;
}
