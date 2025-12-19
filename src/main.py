import os
import logging
from datetime import datetime

#logging configuration
logging.basicConfig(filename='logs/app.log',
                    level= logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def process_data():
    logging.info('Data processing started')
    numbers =[10, 30, 60, 90]
    if not numbers:
       raise valueError('No data to process')
    total = sum(numbers)
    logging.info(f'Total calculated: {total}')
    return total

def main():
    env = os.getenv('APP_ENV','unknown')
    logging.info(f'Running in environment: {env}')
    try:
       result = process_data()
       print(f'Processing successfully. Result = {result}')
       logging.info('process completed successfully')
    except Exception as e:
           logging.error(f'Error occured: {e}')

if __name__ == '__main__':
   main()
