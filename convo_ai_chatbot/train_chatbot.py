import json
import random
import numpy as np
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Activation
from tensorflow.keras.optimizers import SGD
import pickle
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from sklearn.preprocessing import LabelEncoder
import tensorflow as tf

# Fix for Windows TensorFlow
tf.config.run_functions_eagerly(True)

SCRIPT_DIR = '.'

# Load intents
with open('intents.json', encoding='utf-8-sig') as f:
    intents = json.load(f)

print("First 2 intents:")
for i in range(min(2, len(intents))):
    print(f"Tag: {intents[i]['tag']}")
    print(f"Patterns en: {len(intents[i]['patterns']['en'])}")

print(f"Loaded {len(intents)} intents")

stemmer = PorterStemmer()

def tokenize(sentence):
    return [stemmer.stem(w.lower()) for w in word_tokenize(sentence) if w not in ['?', '!', '.', ',']]

# Collect all data
words = []
classes = []
documents = []
ignore_words = ['?']

for intent in intents:
    patterns_all = []
    for lang in intent['patterns']:
        patterns_all.extend(intent['patterns'][lang])
    for pattern in patterns_all:
        w = tokenize(pattern)
        words.extend(w)
        documents.append((w, intent['tag']))
        if intent['tag'] not in classes:
            classes.append(intent['tag'])


words = sorted(list(set(words)))
classes = sorted(list(set(classes)))
print(f"Words: {len(words)}, Classes: {len(classes)}")

# Create training data
training = []
output_empty = [0] * len(classes)

for doc in documents:
    bag = []
    pattern_words = doc[0]
    for w in words:
        bag.append(1 if w in pattern_words else 0)
    output_row = list(output_empty)
    output_row[classes.index(doc[1])] = 1
    training.append([bag, output_row])

training = np.array(training, dtype=object)

train_x = np.array(list(training[:,0]))
train_y = np.array(list(training[:,1]))

print("Training data created")

# Build model
model = Sequential()
model.add(Dense(128, input_shape=(len(train_x[0]),), activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(64, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(len(train_y[0]), activation='softmax'))

from tensorflow.keras.optimizers import SGD

# Recommended way for newer versions
sgd = SGD(learning_rate=0.01, momentum=0.9, nesterov=True)
model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

print("Training model...")
model.fit(train_x, train_y, epochs=200, batch_size=5, verbose=1)
print("Training complete!")

model.save('chat_model.h5')
print("Model saved")

# Save meta
meta = {
    'words': words,
    'classes': classes
}
with open('model_meta.pkl', 'wb') as f:
    pickle.dump(meta, f)

print("Meta saved. Retraining complete! Run test_python.py to verify.")

