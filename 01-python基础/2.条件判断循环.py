scores = [0.1, 0.2, 0.3]
threshold = 0.5
counter = 0
predictions = []
for score in scores:
    if score >= threshold:
        score = 1
        counter += 1
    else:
        score = 0
    predictions.append(score)

print("Predictions:", predictions)
print("Number of scores above threshold:", counter)