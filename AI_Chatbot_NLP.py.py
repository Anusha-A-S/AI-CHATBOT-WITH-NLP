print("===========================")
print('  AI CHATBOT WITH NLP')
print("===========================")
#important libraries
import nltk
from nltk.tokenize import word_tokenize
nltk.download('punkt')
nltk.download('punkt_tab')
import string
from nltk.stem import PorterStemmer
stemmer = PorterStemmer()
from nltk.stem import WordNetLemmatizer
nltk.download('wordnet')
nltk.download('omw-1.4')
lemmatizer = WordNetLemmatizer()
from datetime import datetime

#Dictionary
responses = { 'greeting':'Hi! nice to meet you.',
              'how_are_you': 'Yeah i am good, thank you',
              'name':'Hey, this is me Python 3.14',
              'bye':'Okay Good bye! Have a nice day',
              'thanks':'you are welcome!',
              'help':'You can ask me, i will try to give a best solution for that',
              'weather':"I cannot check live weather, but I hope it's a pleasant day!."}
greetings = ['hello','hi','hey','good morning','good evening','good afternoon']
how_are_you = ['how are you','how are uh','hw r u','how r you','hw r uh']
name_questions = ['what is your name','wt is ur name','who are you','youe name']

# start chatbot
while True:
    user_input = input('You:').lower().strip()
    user_input = user_input.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(user_input)

    stemmed_tokens = []
    for word in tokens:
        stemmed_tokens.append(stemmer.stem(word))
    print("stemmed:",stemmed_tokens)
        
    lemmatized_tokens = []
    for word in tokens:
        lemmatized_tokens.append(lemmatizer.lemmatize(word, pos = 'v'))
    print("lemmatized:",lemmatized_tokens)
    

    if any (word in greetings for word in tokens):
        print("Bot:",responses['greeting'])
    if 'name' in tokens or 'who' in tokens:
        print("Bot:",responses['name'])
    if 'how' in tokens and 'you' in tokens:
        print("Bot:",responses['how_are_you'])
    elif'thanks' in tokens or 'thank' in tokens:
        print('Bot:', responses['thanks'])
    elif user_input == 'bye':
        print("Bot:",responses['bye'])
        break
    elif 'weather' in tokens:
        print("Bot:",responses['weather'])
    elif'help' in tokens:
        print('Bot:',reponses['help'])
    elif 'time' in tokens:
        current_time = datetime.now().strftime('%I:%M %p')
        print('Bot: The current time is', current_time)
    elif 'date' in tokens:
        today = datetime.now().strftime('%d-%m-%Y')
        print("Bot: Today's date is",today)

    else:
        print:("Bot: Sorry, i don't understand.")

