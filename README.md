# kartei2anki

Convert LaTeX flashcards written with the `kartei` document class into formats that can be imported into Anki.

## Status

This project is currently in an early development stage.

## Example

The following LaTeX flashcard uses an `itemize` environment on the back side.

```tex
\begin{karte}{Question?}
    \begin{itemize}
        \item foo
        \item bar
    \end{itemize}
\end{karte}
```

The card is currently parsed into the following internal representation.

```text
Front: Question?
Back: foo bar
```

## Motivation

I maintain a large collection of flashcards written in LaTeX using the kartei document class.
While the cards are well suited for printing and PDF generation, modern spaced-repetition tools such as Anki offer additional learning features.
The goal of this project is to provide a converter from LaTeX flashcards to Anki-compatible formats while preserving as much structure and formatting as possible.

## Acknowledgements

This project is inspired by the excellent [kartei](https://github.com/kellertuer/kartei) LaTeX document class.
Many thanks to the author for creating the original package.

## License

GPL-3.0
