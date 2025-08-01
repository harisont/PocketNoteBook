import argparse
from bs4 import BeautifulSoup

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Convert the mess of PocketBook notes exports into usable Markdown.')
    parser.add_argument('html_path', help='path to an html export')
    args = parser.parse_args()

    with open(args.html_path) as handle:
        soup = BeautifulSoup(handle, 'html.parser')

    title = soup.find("h1").string.split(" - ",2)[1] # removes the date
    author = soup.find("span").string
    print("# Notes from: {}, _{}_".format(author, title))

    snippets = soup.find_all("p", attrs={'class': None})
    postedited_snippets = []
    for snippet in snippets:
        if "bm-text" in snippet.parent["class"]:
            snippet_text = snippet.text
            if snippet_text[-1] in [".", "!", "?"]:
                postedited_snippets.append(snippet_text + "\n\n")
            else:
                postedited_snippets.append(snippet_text + " " )
        elif "bm-note" in snippet.parent["class"]:
            prev_snippet = postedited_snippets[-1]
            postedited_snippets[-1] = "**{}**".format(prev_snippet.strip())
            comment = " [{}] ".format(snippet.text)
            if prev_snippet.endswith("\n\n"):
                postedited_snippets.append(comment + "\n\n")
            else:
                postedited_snippets.append(comment)
        else:
            continue

    text = "".join(postedited_snippets)
    print(text)

    
