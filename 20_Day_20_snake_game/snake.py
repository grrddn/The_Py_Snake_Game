from turtle import Screen, Turtle

MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        segments = []
        for i in range(3):
            segment = Turtle(shape="square")
            segment.penup()
            segment.color("#011D3D")
            segment.goto(-20 * i, 0)
            self.segments.append(segment)
        return segments
    
    def extend(self):
        new_segment = Turtle(shape="square")
        new_segment.penup()
        new_segment.color("#011D3D")
        last_segment = self.segments[-1]
        new_segment.goto(last_segment.xcor(), last_segment.ycor())
        self.segments.append(new_segment)
    
    def move_snake(self):      
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num -1].xcor()
            new_y = self.segments[seg_num -1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        return self.head.forward(MOVE_DISTANCE)
    
    def move_left(self):
        if self.head.heading() == RIGHT:
            pass
        else:
            self.head.setheading(LEFT)
            return self.head.forward(MOVE_DISTANCE)

    def move_right(self):
        if self.head.heading() == LEFT:
            pass
        else:
            self.head.setheading(RIGHT)
            return self.head.forward(MOVE_DISTANCE)

    def move_up(self):
        if self.head.heading() == DOWN:
            pass
        else:
            self.head.setheading(UP)
            return self.head.forward(MOVE_DISTANCE)

    def move_down(self):
        if self.head.heading() == UP:
            pass
        else:
            self.head.setheading(DOWN)
            return self.head.forward(MOVE_DISTANCE)
    

            
    



