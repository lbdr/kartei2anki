from pylatexenc.latexwalker import LatexCharsNode, LatexEnvironmentNode, LatexWalker

latex = r"""
\documentclass{kartei}

\begin{document}

\begin{karte}{Hello}
world
\end{karte}

\begin{karte}{Question?}
    \begin{itemize}
        \item foo
        \item bar
    \end{itemize}
\end{karte}

\end{document}
"""

w = LatexWalker(latex)
nodelist, pos, length = w.get_latex_nodes()

def find_cards(nodes):
    cards = []
    for node in nodes:
        if isinstance(node, LatexEnvironmentNode):
            if node.environmentname == "karte":
                cards.append(node)
            else:
                cards.extend(find_cards(node.nodelist))
    return cards


for card in find_cards(nodelist):
    front = card.nodelist[0].nodelist[0].chars
    back = card.nodelist[1:]
    print("Front:", front)
    print("Back:", back)
