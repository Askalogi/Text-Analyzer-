def reading_book(path) :
    """This is the function that reads and splits the book into its final form"""

    txt = open(f"./{path}")
    whole_book = txt.read()

    # Find the limits of the book inside the Gutenberg txt file 
    limit_start = whole_book.find("START") + 53 # some hard coded corrections 
    limit_end = whole_book.find("END") - 8 # some hard coded corrections

    # Limit the text to the actual book 

    book = whole_book[limit_start : limit_end]

    # Lower all the capital letters and split it into a list variable 

    book_list = book.lower().split()

    return book_list

def word_counter (book_list):
    """This function takes the book list from the 'reading_book' function and outouts a dictionairy of all the unique words in the book and their counts  """
    
    # Initialize an empty dictionairy
    word_dict = {}

    # Create the loop that counts and adds the words 
    for word in book_list :

        if word  in word_dict :
            word_dict[word] += 1

        else :

            word_dict.update({word : 1})

    return word_dict

def statistics(word_dict):
    """This function returns the statistics that we want the top 100 most used words the top 100 longest and also the average length of unique words inside the book """
    # Sorts the unique words by how often they appear 

    sorted_words = sorted(word_dict.items(), key=lambda x: x[1], reverse=True)

    # Number of unique words in the text 
    
    n_unique_words = len(sorted_words)

    # The top 100 words that were seen in the text file 
    
    most_common_wrds = sorted_words[:100]

    # top 10 longest words in the text 

    longest_words = sorted(word_dict.items(), key=lambda x :len(x[0]) , reverse= True)

    longest_wrds = longest_words[:100]

    # world_len_avg outputs the final average length of all unique words 
    counter = 0

    for word in word_dict:
        counter += len(word)


    word_len_avg = round(counter/n_unique_words, 2)

    return most_common_wrds, longest_wrds, word_len_avg


