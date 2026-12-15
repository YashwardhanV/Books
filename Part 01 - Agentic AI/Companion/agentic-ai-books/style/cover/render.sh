set -eu
weasyprint template.html cover.pdf
pdftoppm -f 1 -singlefile -scale-to 2560 -png cover.pdf cover
pdftoppm -f 1 -singlefile -scale-to 640 -png cover.pdf preview
rm cover.pdf
