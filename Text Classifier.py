from textblob import TextBlob

# Counters for sentiment types
positive_count = 0
negative_count = 0
neutral_count = 0

# Output file to store results
output_file = "sentiment_results.txt"

print("🤖 Simple AI-Powered Text Classifier")
print("Type 'exit' to stop.\n")

while True:
    # Take user input
    text = input("Enter your sentence: ")

    if text.lower() == 'exit':
        break

    # Analyze sentiment using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    # Classify based on polarity score
    if polarity > 0.1:
        sentiment = "Positive"
        positive_count += 1
    elif polarity < -0.1:
        sentiment = "Negative"
        negative_count += 1
    else:
        sentiment = "Neutral"
        neutral_count += 1

    # Output result
    print(f"Sentiment: {sentiment}\n")

    # Save to file (optional)
    with open(output_file, "a", encoding="utf-8") as f:
        f.write(f"Input: {text}\nSentiment: {sentiment}\n\n")

# Print session summary (optional)
print("\n📊 Session Summary:")
print(f"Positive: {positive_count}")
print(f"Negative: {negative_count}")
print(f"Neutral : {neutral_count}")