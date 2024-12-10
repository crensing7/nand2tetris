import curses
from cpu import cpu


def pc():
    processor = cpu(32, 24577)
    processor.reset()
    while True:
        try:
            processor.cycle()
        except IndexError:
            print('No more instructions!')
            break


pc()




















## Implement screen optimization after we get it working
## Should have been using a numpy array this entire time but fuck it
##   im not gonna rewrite the entire code base
