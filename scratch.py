import re
from dataclasses import dataclass
from pylatexenc.latexwalker import LatexCharsNode, LatexEnvironmentNode, LatexWalker, LatexNode


@dataclass
class Card:
    front: str
    back: str


def find_environment_nodes_by_name(nodelist, name: str):
    environment_nodes = []
    for node in nodelist:
        if isinstance(node, LatexEnvironmentNode):
            if node.environmentname == name:
                environment_nodes.append(node)
            else:
                environment_nodes.extend(
                    find_environment_nodes_by_name(node.nodelist, name)
                )

    return environment_nodes


def extract_items(itimize: LatexEnvironmentNode):
    items = []
    for i in itimize.nodelist:
        if isinstance(i, LatexCharsNode):
            text = get_text(i)
            if text:
                items.append(text)

    return items


def render_itemize(itemize: LatexEnvironmentNode) -> str:
    items = extract_items(itemize)

    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def get_text(node: LatexCharsNode):
    text = str(node.chars).replace("\n", " ")
    text = re.sub(" +", " ", text)

    return text.strip()


def parse_latex(text: str) -> list[Card]:
    w = LatexWalker(text)
    nodelist, _, _ = w.get_latex_nodes()

    cards = []

    for card_node in find_environment_nodes_by_name(nodelist, "karte"):
        front = card_node.nodelist[0].nodelist[0].chars
        back = render_nodes(card_node.nodelist)

        cards.append(Card(front=front, back=back))

    return cards


def render_nodes(nodes: list[LatexNode]) -> str:
    parts = []

    for node in nodes:
        if isinstance(node, LatexCharsNode):
            text = get_text(node)
            if text:
                parts.append(text)

        elif isinstance(node, LatexEnvironmentNode):
            if node.environmentname == "itemize":
                parts.append(render_itemize(node))

    return " ".join(parts)
