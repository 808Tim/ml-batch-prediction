import time

import schedule

from batch_predict import run

schedule.every(5).minutes.do(run)

if __name__ == "__main__":
    run()
    while True:
        schedule.run_pending()
        time.sleep(1)
