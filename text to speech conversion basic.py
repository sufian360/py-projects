# Import the pyttsx3 library which is used for text-to-speech conversion
import pyttsx3

# Initialize the pyttsx3 engine, which allows text-to-speech functionality
text_speech = pyttsx3.init()

# Prompt the user to enter text that they want to convert to speech
answer = input("What you want to convert to speech: ")

# Use the 'say' method to pass the input text to the speech engine
text_speech.say(answer)

# Run the speech engine to process the text and output the speech
text_speech.runAndWait()
