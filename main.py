from sentiment_parser import *

def classify(score):
    if score > 0.6:
        return "very positive"
    elif score > 0.1:
        return "positive"
    elif score > -0.1:
        return "neutral"
    elif score > -0.6:
        return "negative"
    else:
        return "very negative"

def score_whole(text):
    tokens = get_filtered_tokens(text)
    tree_root = tree_builder(tokens)
    score = compute_score(tree_root)
    label = classify(score)
    return f"This text is {label} --> {score}"

def main():
    running = True
    text = ""
    while running:
        comm = input("here are the commands [.score, .tree, .new_text, .quit]:")
        if comm == ".new_text":
            text = input ("Enter Text:")
        elif comm == ".score":
            if text == "":
                print("no text to score")
            else:
                print(score_whole(text))
        elif comm == ".tree":
            tokens = get_filtered_tokens(text)
            tree_root = tree_builder(tokens)
            print(tree_root)
        elif comm == ".quit":
            running = False
            print("----finished running----")
        else:
            print("command not recognized")

main()
    
