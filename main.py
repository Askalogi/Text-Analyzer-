from automated_text_analyzer import reading_book, word_counter, statistics

#! INSERT THE TXT FILE NAME HERE  
print(" Enter the file name here with .txt as its saved in your directory")

txt_file_name = input()
book_title = str(txt_file_name.removesuffix(".txt"))

if __name__ == "__main__":
    book_list = reading_book(path=txt_file_name)
    word_dict = word_counter(book_list=book_list)
    most_common_wrds, longest_wrds, word_len_avg = statistics(word_dict=word_dict)


print(f"100 Most common words in {book_title}, {most_common_wrds}\n")
print(f"100 Longest words in  {book_title}, {longest_wrds}\n")
print(f"Average length of unique words in {book_title}, {word_len_avg}\n")

