# main.py
# Text Analyzer CLI - connects utils.py + analyzer.py

import utils
import analyzer

def main():
    print("\n=== TEXT ANALIZER ===")
    
    #1 Get user input:
    text = input('Enter some text : ')

    #2 Clean text (utils module):
    cleaned_text = utils.clean_text(text)

    #3 Split into words (utils module):
    words = utils.split_words(cleaned_text)

    #4 Analyze the data (analyzer module):
    total_words = analyzer.get_word_count(words)
    unique_words = analyzer.get_unique_words(words)
    frequancy = analyzer.get_word_frequancy(words)
    most_common = analyzer.get_most_common_words(frequancy)

    #5 Display Results
    print("\n--- Results ---")
    print(f'Total Words : {total_words}')
    print(f'Unique Words: {unique_words}')
    print(f'Most Common Words : {most_common}')

    print("\n--- Word Frequency ---")
    for word , count in frequancy.items():
        print(f"{word} : {count}")

#This ensures that the program only runs when executed directly
if __name__ == "__main__":
    main()

"""
FLOW EXPLANATION:

User Input → utils.clean_text → utils.split_words → analyzer functions → output

This is MODULE FLOW:
- utils.py = preprocessing
- analyzer.py = logic
- main.py = orchestration (controls everything)
"""