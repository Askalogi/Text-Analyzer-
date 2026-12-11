txt = open("./The_Prince.txt")
whole_book = txt.read()
test_text = "This is a TEST text that we are going to be trying in order to Test some of the text before we apply it on the entirety of the Prince this this this"


# There are methods to finding where is the start and the end of the project 

#! print(whole_book.find("START")) 
#! print(whole_book.find("END"))

#! print(len("*** START OF THE PROJECT GUTENBERG EBOOK THE PRINCE ***")) # 55 - 2 for the spaces 53 length
#! print(len("*** END ")) # 8 length

# Now we can format this into the actual book without the ohter details 

book = whole_book[811+53 : 283507 - 8 ]

# Testing 

# list_test = test_text.lower().split()
# word_counter = {}

# for word in list_test :

#     if word  in word_counter :
#         word_counter[word] += 1

#     else :

#         word_counter.update({word : 1})

# print(word_counter)

book_list = book.lower().split()

word_dict = {}

for word in book_list :

    if word  in word_dict :
        word_dict[word] += 1

    else :

        word_dict.update({word : 1})

# print(word_dict)
# Words sorted by their instances 
sorted_words = sorted(word_dict.items(), key=lambda x: x[1], reverse=True)

# Number of unique words in the text 
n_unique_words = len(sorted_words)
# The top 100 words that were seen in the text file 
top_100 = sorted_words[:100]

# world_len_avg outputs the final average length of all unique words 
counter = 0
for word in word_dict:
    counter += len(word)


word_len_avg = round(counter/n_unique_words, 2)


print(word_len_avg)

# top 10 longest words in the text 

longest_words = sorted(word_dict.items(), key=lambda x :len(x[0]) , reverse= True)

print(longest_words[:100])
