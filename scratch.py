import re
from pylatexenc.latexwalker import LatexCharsNode, LatexEnvironmentNode, LatexWalker

latex = r"""
\documentclass{kartei}

\begin{document}

\begin{karte}{Hello}
world one
two
this is a whole sentence

three
\end{karte}

\begin{karte}{Question?}
    \begin{itemize}
        \item foo
        \item bar
    \end{itemize}
\end{karte}

\begin{karte}{Another question?}
    foo
    \begin{itemize}
        \item bar
    \end{itemize}
\end{karte}
\end{document}

\begin{karte}{Double list?}
    \begin{itemize}
        \item foo
        \item bar
    \end{itemize}
    \begin{itemize}
        \item foo
        \item bar
    \end{itemize}
\end{karte}
"""

w = LatexWalker(latex)
nodelist, pos, length = w.get_latex_nodes()

def find_environment_nodes_by_name(nodelist, name: str):
    environment_nodes = []
    for node in nodelist:
        if isinstance(node, LatexEnvironmentNode):
            if node.environmentname == name:
                environment_nodes.append(node)
            else:
                environment_nodes.extend(find_environment_nodes_by_name(node.nodelist, name))
    return environment_nodes


def extract_items(itimize: LatexEnvironmentNode):
    items = []
    for i in itimize.nodelist:
        if isinstance(i, LatexCharsNode):
            text = get_text(i)
            if text:
                items.append(text)

    return items


def get_text(node: LatexCharsNode):
    text = str(node.chars).replace("\n", " ")
    text = re.sub(' +', ' ', text)
    return text.strip()


for card in find_environment_nodes_by_name(nodelist, "karte"):
    front = card.nodelist[0].nodelist[0].chars
    back_nodes = card.nodelist[1:]
    print("Front:", front)

    back = ""
    for n in back_nodes:
        if isinstance(n, LatexCharsNode):
            back += get_text(n) + " "

        if isinstance(n, LatexEnvironmentNode):
            if n.environmentname == "itemize":
                items = extract_items(n)
                back += " ".join(items) + " "

    print("Back:", back)
    print()
