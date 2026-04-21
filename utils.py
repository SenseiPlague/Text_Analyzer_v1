def clean_text(text):
    #everything lowercase
    text = text.lower()
    #removes punctuation
    text = text.replace("," , "").replace(".", "")
    return text
def split_words(text):
    #splits into a list of words
    return text.split()