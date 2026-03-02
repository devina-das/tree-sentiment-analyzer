import nltk
from nltk.corpus import sentiwordnet as swn

class Node:
    def __init__(self, token):
        self.word = token[0]
        self.tag = token[1]
        self.children = []
        self.score = get_word_score(token[0])

    def __repr__(self, level = 0):
        indent = "      " * level
        result = f"{indent}{self.word} ({self.tag})\n"
        for child in self.children:
            result += child.__repr__(level + 1)
        return result


sentiment_tags = {"JJ", "JJR", "JJS", "VB", "VBN", "VBD"}

def get_filtered_tokens(text):
    tokens = nltk.word_tokenize(text)
    tagged = list(nltk.pos_tag(tokens))
    useful = []
    for word, tag in tagged:
        if tag in sentiment_tags or tag in {"CC", "RB"} or word.lower() == "not":
            useful.append((word.lower(), tag))
    return useful


def conjugate(tokens):
    for i in range(len(tokens)):
        if tokens[i][1] == "CC":
            return i
    return -1

def tree_builder(tokens):
    if len(tokens) == 0:
        return None
    if len(tokens) == 1:
        return Node(tokens[0])
    root = None
    idx = conjugate(tokens)
    if idx  == -1:
        root = Node(tokens[0])
        root.children.append(tree_builder(tokens[1:]))
    else:
        root = Node(tokens[idx])
        root.children.append(tree_builder(tokens[:idx]))
        root.children.append(tree_builder(tokens[idx + 1:]))
    return root

def get_word_score(word):
    synsets = list(swn.senti_synsets(word, pos="a"))
    if len(synsets) == 0:
        synsets = list(swn.senti_synsets(word, pos="r"))
    if len(synsets) == 0:
        synsets = list(swn.senti_synsets(word))
    if len(synsets) == 0:
        return 0    
    score = 0
    for s in synsets:
        score += s.pos_score() - s.neg_score()
    return score / len(synsets)

def compute_score(root):
    if root is None:
        return 0
    if root.score != 0 and root.tag != "RB":
        return root.score
    if root.tag == "RB":
        if len(root.children) == 0:
            return root.score
        child_score = compute_score(root.children[0])
        if root.word == "not":
            return -child_score
        else: 
            return 1.5 * child_score
    if root.children:
        score = 0
        for child in root.children:
            score += compute_score(child)
        return score / len(root.children)
    return 0
    
