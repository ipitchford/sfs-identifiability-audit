#!/bin/sh
set -eu

cd "$(dirname "$0")/.."

# Freeze PDF timestamps so repeated builds from the candidate source are
# byte-identical under the recorded toolchain.
export SOURCE_DATE_EPOCH=1787227388
export FORCE_SOURCE_DATE=1
export TZ=UTC

pandoc manuscript/what_finite_expected_spectrum_can_identify.md \
  --from markdown+raw_tex+tex_math_single_backslash \
  --standalone \
  --toc \
  --number-sections \
  --pdf-engine=pdflatex \
  --include-in-header=manuscript/preamble.tex \
  --metadata title="What a Finite Expected Spectrum Can Identify" \
  --metadata author="Anonymous" \
  --variable papersize=letter \
  --variable geometry:margin=1in \
  --variable fontsize=10pt \
  --output manuscript/what_finite_expected_spectrum_can_identify.pdf

# pdfTeX randomises the trailer ID even with frozen timestamps. Replace both
# fixed-width IDs without changing file length or cross-reference offsets, then
# validate the resulting PDF structure. The file is not encrypted, so the ID is
# not used for key derivation.
perl -0pi -e '
  BEGIN { $fixed = "31415926535897932384626433832795" }
  $count += s{(/ID\s*\[\s*<)[0-9A-Fa-f]{32}(>\s*<)[0-9A-Fa-f]{32}(>\s*\])}{$1.$fixed.$2.$fixed.$3}e;
  END { die "expected exactly one PDF trailer ID\n" unless $count == 1 }
' manuscript/what_finite_expected_spectrum_can_identify.pdf
qpdf --check manuscript/what_finite_expected_spectrum_can_identify.pdf >/dev/null
