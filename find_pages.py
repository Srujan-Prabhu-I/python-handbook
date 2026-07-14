import sys

def main():
    with open('temp.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    pages = content.split('\x0c')
    
    diagrams = {
        "Python Execution Model": "2. The Execution Model (High Level)",
        "Memory Reference Model": "Why Beginners Get Confused",
        "List Dynamic Array": "Internal Structure: Dynamic Array",
        "Dictionary Hash Table": "Internal Structure: Hash Table",
        "LEGB Scope Rule": "Scope and the LEGB Rule",
        "Decorator Flow": "When you write @timer, Python is doing this under the hood",
        "Iterator Protocol": "1. The Iterator Protocol",
        "Generator Lifecycle": "### Generator Lifecycle",
        "Stack vs Heap": "Stack: Stores function call frames"
    }
    
    results = {k: [] for k in diagrams}

    for i, page_text in enumerate(pages):
        page_num = i + 1
        for name, phrase in diagrams.items():
            if phrase.lower().replace('#', '').strip() in page_text.lower().replace('#', '').strip():
                results[name].append(page_num)

    for name, page_nums in results.items():
        if page_nums:
            print(f"{name}: Page {page_nums[0]}")
        else:
            print(f"{name}: NOT FOUND")

if __name__ == '__main__':
    main()
