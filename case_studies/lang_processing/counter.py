def count_words(text):
    """Counts the number of times each word occurs in the test(str). Return dictionary where keys are unique words and values are word counts.Skips punctuation."""
    text=text.lower()
    skips=[".",",",":",";","'",'"']
    for ch in skips:
        text = text.replace(ch, "")
    word_counts={}
    for word in text.split(" "):
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
    return word_counts

from collections import Counter

def count_words_fast(text):
    """Counts the number of times each word occurs in the test(str). Return dictionary where keys are unique words and values are word counts.Skips punctuation."""
    text=text.lower()
    skips=[".",",",":",";","'",'"']
    for ch in skips:
        text = text.replace(ch, "")

    word_counts= Counter(text.split(" "))
    return word_counts


def read_book(title_path):
    """This function will read a book and return it as  a string."""
    with open(title_path, "r", encoding="utf8") as current_file:
        text =  current_file.read()
        text = text.replace("\n", "").replace("\r", "")
        
        return text
    
def word_stats(word_counts):
    """Return number of unique words and word frequencies."""
    num_unique = len(word_counts)
    counts = word_counts.values()

    return (num_unique,counts)


#reading multiple files(reading directory)
import os
book_dir = "./Books"

#using pandas to keep track of the book statistics
import pandas as pd
#creates an empty table/dataframe that has these columns as headers
stats=pd.DataFrame(columns=("lang","author","title","length","unique"))
title_num = 1

for language in os.listdir(book_dir):
    for author in os.listdir(book_dir + "/" +"language"):
        for title in os.listdir(book_dir + "/" + language + "/" + author):
           input_file = book_dir + "/" + language + "/" + author + "/" + title
           print(input_file)
           text = read_book(input_file)
           (num_unique, counts) = word_stats(count_words(text))
           stats.loc[title_num] = language, author.capitalize, title.replace(".txt",""), sum(counts), num_unique
           title_num += 1

import matplotlib.pyplot as plt
plt.figure(figsize=(10,10))
subset=stats[stats.language == "English"]
plt.loglog(subset.length, subset.unique, "o", label = "English", color = "crimson")
subset=stats[stats.language == "French"]
plt.loglog(subset.length, subset.unique, "o", label = "French", color = "forestgreen")
subset=stats[stats.language == "German"]
plt.loglog(subset.length, subset.unique, "o", label = "German", color = "orange")
subset=stats[stats.language == "Portuguese"]
plt.loglog(subset.length, subset.unique, "o", label = "Portuguese", color = "blueviolet")
plt.legend()
plt.xlabel("Book length")
plt.ylabel("Number of unque words")
plt.savefig("lang_plot.pdf")

