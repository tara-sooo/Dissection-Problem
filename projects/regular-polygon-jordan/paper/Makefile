PYTHON ?= python3
LATEX ?= pdflatex
NAME = regular-polygon-jordan
FLAGS = -halt-on-error -file-line-error -interaction=nonstopmode -jobname=$(NAME)
export SOURCE_DATE_EPOCH ?= 1798329600

.PHONY: all check pdf clean
all: check pdf

check:
	$(PYTHON) -B compare.py

pdf:
	$(LATEX) $(FLAGS) main.tex
	$(LATEX) $(FLAGS) main.tex
	$(LATEX) $(FLAGS) main.tex
	! grep -Eq 'undefined references|multiply defined|Overfull|^! |Missing character:' $(NAME).log

clean:
	rm -f $(NAME).aux $(NAME).log $(NAME).out $(NAME).toc
