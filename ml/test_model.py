from ml.utils.predict_emotion import predict_emotion

examples = [

    "I am so happy today!",

    "I feel very lonely.",

    "You made me angry.",

    "I love talking to you.",

    "Wow! That's unbelievable!",

    "I'm scared about tomorrow."
]

for sentence in examples:

    emotion = predict_emotion(sentence)

    print(sentence)
    print("Prediction:", emotion)
    print("-" * 40)