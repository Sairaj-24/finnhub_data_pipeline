import json
import time
import os
from textblob import TextBlob

FILE_PATH = "stream.jsonl"

def getPred_label(pred,headline):
    # pred = int(pred)

    if pred > 0 :
        print(f"{headline} : POSITIVE {pred:.2f}")
    elif pred < 0:
        print(f"{headline} : NEGATIVE {pred:.2f}")
      

def run_consumer():

    while not os.path.exists(FILE_PATH):
            print("waiting for producer to create the stream.jsonl file")
            time.sleep(0.1)

    with open(FILE_PATH,"r") as f:
        #  f.seek(0,2)
         print("connected to the stream")

         while True:
               line = f.readline()

               if not line:
                     time.sleep(0.1)
                     continue
               try:
                     data = json.loads(line)

                     data_inp = data['headline']

                     blob = TextBlob(data_inp)
                     
                     pred_score = blob.sentiment.polarity

                     getPred_label(pred_score, data_inp)


                
               except Exception as e:
                     print(f"error {e}")
                     continue
                

if __name__=="__main__":
      run_consumer()