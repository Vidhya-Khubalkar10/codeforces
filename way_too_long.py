# Sometimes some words like "localization" or "internationalization" are so long that writing them many times in one text is quite tiresome.
 
# Let's consider a word too long, if its length is strictly more than 10 characters. All too long words should be replaced with a special abbreviation.
 
# This abbreviation is made like this: we write down the first and the last letter of a word and between them we write the number of letters between the first and the last letters. That number is in decimal system and doesn't contain any leading zeroes.
 
# Thus, "localization" will be spelt as "l10n", and "internationalization» will be spelt as "i18n".
 
# You are suggested to automatize the process of changing the words with abbreviations. At that all too long words should be replaced by the abbreviation and the words that are not too long should not undergo any changes.
 
# Input
# The first line contains an integer n (1 ≤ n ≤ 100). Each of the following n lines contains one word. All the words consist of lowercase Latin letters and possess the lengths of from 1 to 100 characters.
 
# Output
# Print n lines. The i-th line should contain the result of replacing of the i-th word from the input data.
 
# Examples
# Input
# 4
# word
# localization
# internationalization
# pneumonoultramicroscopicsilicovolcanoconiosis
 
# Output
# word
# l10n
# i18n
# p43s


# word = input("Enter a word: ")
# abbreviation = str(len(word[1:])-1)
# new_word = ""



# if len(word) > 10:
#     new_word = word[0]+ abbreviation +word[-1]
#     print(new_word)
# else:
#     print(word)

n = int(input("Enter number of words you will enter: "))
word_list = []
new_word_list = []
for i in range(n):
    word_list.append((input("Enter a Word: ")))

for word in word_list:
        if len(word) > 10:
            abbreviation = str(len(word[1:])-1)
            new_word_list.append(word[0]+ abbreviation +word[-1])
        else:
             new_word_list.append(word)
for new_word in new_word_list:
             print(new_word)