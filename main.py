from sentiment_parser import *

def classify_score(score):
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

def main():
    user_input = input("Enter text: ")
    tokens = get_filtered_tokens(user_input)
    tree_root = tree_builder(tokens)
    score = compute_score(tree_root)
    label = classify_score(score)
    text = f"This text is {label} --> {score}"
    print(text)

main()