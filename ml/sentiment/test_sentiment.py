from predict_sentiment import predict_sentiment

while True:
    text = input("Enter message: ")

    if text.lower() == "exit":
        break

    sentiment = predict_sentiment(text)

    print("Sentiment:", sentiment)