import logging

logging.basicConfig(
    filename='app1.log',
    filemode='w',
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.DEBUG 
)

logging.debug('test debug')



