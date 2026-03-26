from circuit import breaker
from external_services import fragile_function
from datetime import datetime
from time import sleep

if __name__ =='__main__':
    while True:
        print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'), end='')

        try:
            breaker(fragile_function)()

        except Exception as e:
            print(' / {} {}'.format(type(e), e), end='')
        finally:
            print('')
            sleep(1)

# The while True alongside sleep basically simulates a steady stream of request entering the server to the function every 1s
# The try catch block is used to handle the exception returned by the circuit breaker to prevent the entire process from crashing