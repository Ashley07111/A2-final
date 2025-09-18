'''

Ashley Im
Assignment 2

'''

from graphics import *
from Dice import *

class Horse:
    def __init__(self, speed, y, image, window):
        self.speed = speed
        self.y_pos = y
        self.image = image
        self.window = window
        self.x_pos = 0
        self.dice = Dice(speed)

    def move(self):
        dice = self.dice.roll()
        self.x_pos += dice

    def draw(self):
        self.image.undraw()
        self.image.draw_at_pos(self.window, self.x_pos, self.y_pos)

    def crossed_finish_line(self, finish_x):
        return self.x_pos >= finish_x


def main():
    win = GraphWin("Horse Race", 700, 350)
    win.setBackground("pink")

    horse1_image = Image(Point(0, 100), "S.gif")
    horse2_image = Image(Point(0, 200), "P.gif")

    horse1 = Horse(6, 100, horse1_image, win)
    horse2 = Horse(6, 200, horse2_image, win)

    start_text = Text(Point(350, 20), "Click to start the race")
    start_text.draw(win)
    win.getMouse()
    start_text.undraw()

    finish_line = Line(Point(600, 0), Point(600, 350))
    finish_line.setOutline("Orange")
    finish_line.draw(win)

    while not (horse1.crossed_finish_line(600) or horse2.crossed_finish_line(600)):
        horse1.move()
        horse2.move()

        horse1.draw()
        horse2.draw()
        update()

        time.sleep(0.04)

    if horse1.crossed_finish_line(600) and horse2.crossed_finish_line(600):
        result_text = Text(Point(350, 50), "Tie")

    elif horse1.crossed_finish_line(600):
        result_text = Text(Point(350, 50), "Horse1 is the winner!")

    else:
        result_text = Text(Point(350, 50), "Horse2 is the winner!")

    result_text.draw(win)
    win.getMouse()
    win.close()


if __name__ == "__main__":
    main()