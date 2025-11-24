import pandas as pb

df = pb.read_csv("financial_fraud_detection_dataset.csv", chunksize=50)

for chink in df:
    print(chink)
