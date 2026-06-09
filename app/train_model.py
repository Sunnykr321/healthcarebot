import json, pickle, numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Embedding, GlobalAveragePooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder

# Load intents
with open('app/intents.json') as f:
    data = json.load(f)

sentences, labels, responses = [], [], {}

for intent in data['intents']:
    responses[intent['tag']] = intent['responses'][0]
    for pattern in intent['patterns']:
        sentences.append(pattern.lower())
        labels.append(intent['tag'])

# Encode labels
le = LabelEncoder()
labels_encoded = le.fit_transform(labels)

# Tokenize
tokenizer = Tokenizer(oov_token="<OOV>")
tokenizer.fit_on_texts(sentences)
sequences = tokenizer.texts_to_sequences(sentences)
padded = pad_sequences(sequences, padding='post', maxlen=20)

# Build Model
model = Sequential([
    Embedding(len(tokenizer.word_index)+1, 16, input_length=20),
    GlobalAveragePooling1D(),
    Dense(64, activation='relu'),
    Dropout(0.4),
    Dense(32, activation='relu'),
    Dense(len(le.classes_), activation='softmax')
])

model.compile(loss='sparse_categorical_crossentropy',
              optimizer='adam', metrics=['accuracy'])

model.fit(padded, labels_encoded, epochs=200, verbose=1)

# Save everything
model.save('app/chatbot_model.h5')
with open('app/tokenizer.pkl', 'wb') as f: pickle.dump(tokenizer, f)
with open('app/label_encoder.pkl', 'wb') as f: pickle.dump(le, f)
with open('app/responses.pkl', 'wb') as f: pickle.dump(responses, f)

print("Model trained and saved!")