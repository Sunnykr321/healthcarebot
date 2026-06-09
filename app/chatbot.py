import pickle, numpy as np, os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

def get_response(user_input):
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing.sequence import pad_sequences

    model     = load_model('app/chatbot_model.h5')
    with open('app/tokenizer.pkl',     'rb') as f: tokenizer = pickle.load(f)
    with open('app/label_encoder.pkl', 'rb') as f: le        = pickle.load(f)
    with open('app/responses.pkl',     'rb') as f: responses = pickle.load(f)

    seq    = tokenizer.texts_to_sequences([user_input.lower()])
    padded = pad_sequences(seq, padding='post', maxlen=20)
    pred   = model.predict(padded, verbose=0)
    tag    = le.inverse_transform([np.argmax(pred)])[0]
    confidence = np.max(pred)

    if confidence < 0.4:
        return "I'm not sure about that. Please consult a doctor for accurate advice."
    return responses.get(tag, "Please consult a doctor.")