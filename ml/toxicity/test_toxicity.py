from predict_toxicity import predict_toxicity

while True:

    text = input("Enter message: ")

    if text.lower() == "exit":
        break

    result = predict_toxicity(text)

    print("Prediction:", result)