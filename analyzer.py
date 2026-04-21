def get_word_count(words): 
    return len(words)
#counts the words

def get_unique_words(words):
    return set(words)
#removes duplicates

def get_word_frequancy(words):
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq
#building a dictionary

def get_most_common_words(freq_dict):
    return(max(freq_dict , key=freq_dict.get))
#Looks at dictionary values (counts) - freq_dict is getting the dict from main.py
#Returns the word with highest frequency
