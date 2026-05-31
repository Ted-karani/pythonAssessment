""" 
i use input for prompting the user a question like to enterthe word he wants to look for
for example word = input(" enter word")
then at end i run this print( other stuff, word)
i also use if statement and use only 2 == not 3, for if statement, remember else
i remember to use f string, like curly braces

i also use integer for numbers like a= int(input("enetr number: "))
then at end i print(f"your number is {a}")

i import random incase i need to generate a number
i also use while or if and or and not and and
i add the q to quit, basically i can use this example from canvas:  

user_input = input("Enter your current step count (or 'q' to quit): ")

    if user_input === "q" or user_input === "quit":
        break
        
 i also use the array and the .index
 i aslo use tuples and lists(really heavy part ig) especially for finding most used word and stuff

for the article i just use an array to store it like articletext[ (then i store it here if possible)]       

i aslo use dictionary and key value pairs
and strings

i use len to return number of characters in a string

i also use this:

 isupper(): Checks if the character is uppercase (A-Z).
islower(): Checks if the character is lowercase (a-z).
isdigit(): Checks if the character is a number (0-9).
isalnum(): Checks if the character is alphanumeric (a letter or number). We can then negate this check char.isalnum()) to identify symbols (not alphanumeric).

i also use file handling and logging

i import this if needed : from mathtools.arithmetic import add, subtract, multiply, divide
i can also use input validation
i also use functions:

objectives: Counting the number of times a specific word is used(count_specific_word(str, str)(Edge Cases: If no matches are found, the function should return 0.))
Identifying the most common word(identify_most_common_word(str)(Edge Cases: An empty string should return None.))
Calculating the average length of words(calculate_average_word_length(str)(Edge Cases: An empty string should return 0.))
Counting the number of paragraphs(count_paragraphs(str)(Edge Cases: An empty string should return 1.))
Counting the number of sentences in the text.(count_sentences(str)(Edge Cases: An empty string should return 1.))


i ensure to use these: r"\w+\b" matchwords with no punctuation
r"(?<=[.!?])+" used to split on sentences
"\n\n" split linebreak


"""


article = """ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the "Apple Pie Master," this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. "This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results," Doe explained.

Unpacking the Technology

The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, "The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one."

Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

User-Friendly Features

ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. "We want to cater to all taste preferences, from the traditional to the adventurous," said marketing director, Tom Nguyen.

The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

Environmental and Economic Impact

ACME Inc. is also proud of the Apple Pie Master's environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. "Sustainability is at the core of all our product designs," emphasized environmental consultant Lisa Green, who collaborated on the project.

Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

Market Response and Availability

The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, "It's like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings."

ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

The Future of Automated Baking

Looking ahead, ACME Inc. plans to expand its range of automated baking machines. "The Apple Pie Master is just the beginning," said CEO Jane Doe. "We're exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking."

The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations."""



def count_specific_word(text, word):
    if text == "":
        return 0
    count = 0
    words = text.split()
    for w in words:
        clean = ""
        for char in w:
            if char.isalnum():
                clean = clean + char
        if clean.upper() == word.upper():
            count = count + 1
    return count



def identify_most_common_word(text):
    if text == "":
        return None
    words = text.split()
    word_counts = {}
    for w in words:
        
        clean = ""
        for char in w:
            if char.isalnum():
                clean = clean + char
        if clean == "":
            continue
        if clean in word_counts:
            word_counts[clean] = word_counts[clean] + 1
        else:
            word_counts[clean] = 1
    most_common = ""
    highest = 0
    for key in word_counts:
        if word_counts[key] > highest:
            highest = word_counts[key]
            most_common = key
    return most_common



def calculate_average_word_length(text):
    if text == "":
        return 0
    words = text.split()
    total = 0
    count = 0
    for w in words:
        clean = ""
        for char in w:
            if char.isalnum():
                clean = clean + char
        if clean != "":
            total = total + len(clean)
            count = count + 1
    average = total / count
    return float(average)



def count_paragraphs(text):
    if text == "":
        return 1
    paragraphs = text.split("\n\n")
    count = 0
    for p in paragraphs:
        if p != "":
            count = count + 1
    return count



def count_sentences(text):
    if text == "":
        return 1
    count = 0
    for char in text:
        if char == "." or char == "!" or char == "?":
            count = count + 1
    return count



print("Welcome to the News Article Analyzer!")

user_input = input("Enter the word you want to search for (or 'q' to quit): ")

while user_input != "q" and user_input != "quit":

    word_count = count_specific_word(article, user_input)
    print(f"The word '{user_input}' appears {word_count} times in the article.")

    most_common = identify_most_common_word(article)
    print(f"The most common word in the article is: {most_common}")

    avg_length = calculate_average_word_length(article)
    print(f"The average word length in the article is: {avg_length:.2f} characters")

    paragraphs = count_paragraphs(article)
    print(f"The number of paragraphs in the article is: {paragraphs}")

    sentences = count_sentences(article)
    print(f"The number of sentences in the article is: {sentences}")

    user_input = input("\nEnter another word to search for (or 'q' to quit): ")

print("Goodbye!")