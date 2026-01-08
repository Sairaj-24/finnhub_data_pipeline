import finnhub
import os
import json,time
from dotenv import load_dotenv
import finnhub.client

load_dotenv()
API_KEY = os.getenv("FINNHUB_API_KEY") 

finnhub_client = finnhub.Client(api_key=API_KEY)
FILE_PATH = "stream.jsonl"

# new_list = finnhub_client.company_news('AAPl', _from='2026-01-01', to='2026-01-02')

# print(new_list[0]['headline'])


def run_producer():
    lastid = 0

    while True:
        try:
            # news = finnhub_client.company_news('AAPl', _from='2026-01-01',to='2026-01-02')
            news = finnhub_client.general_news('general',min_id=0)


            for item in reversed(news):
                newsid = item['id']

                if newsid > lastid :
                    datacreate = {
                        "id":newsid,
                        "headline":item['headline'],
                        "summary":item['summary']
                    }

                    with open(FILE_PATH,"a") as f:
                        f.write(json.dumps(datacreate)+"\n")

                    lastid = newsid

            print("Sleeping for 60 sec")
            time.sleep(60)

        except Exception as e:
            print(f"Error : {e}")
            time.sleep(10)

if __name__ == "__main__":
    run_producer()