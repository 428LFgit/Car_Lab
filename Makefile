##
# Car Lab
#
# @file
#

all: clean sources pdf


sources: example.bib 
	pdflatex --shell-escape example.tex
	bibtex example
	pdflatex --shell-escape example.tex

pdf: example.bib example.tex
	pdflatex --shell-escape example.tex

clean:
	rm -f example.aux example.bbl example.blg example.log example.out example.pdf


# end
