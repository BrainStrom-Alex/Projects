from turtle import Turtle
length = [2.5, 3]
color = [("#00BFFF", "#005F99"), ("#39FF14", "#168000"), ("#FFD700", "#A66B00"), ("#FF4D8D", "#A80048")]

class Block:
    def __init__(self):
        self.block1 = []
        self.block2 = []
        self.blocks()
        self.position()

    def blocks(self):
        for col in color:
            for _ in range(0,7):
                t = Turtle("square")
                t.color(col[1], col[0])
                t.speed(0)
                t.penup()
                t.shapesize(stretch_wid=2, stretch_len=length[0], outline=2)
                self.block1.append(t)
            for __ in range(0,4):
                t = Turtle("square")
                t.speed(0)
                t.color(col[1], col[0])
                t.penup()
                t.shapesize(stretch_wid=2, stretch_len=length[1], outline=2)
                self.block2.append(t)

    def position(self):
        #First Row
        self.block1[0].goto(-280,80)
        self.block1[1].goto(-228,80)
        self.block1[2].goto(-114, 80)
        self.block1[3].goto(62, 80)
        self.block1[4].goto(114, 80)
        self.block1[5].goto(166, 80)
        self.block1[6].goto(280, 80)

        self.block2[0].goto(-171,80)
        self.block2[1].goto(-57,80)
        self.block2[2].goto(5,80)
        self.block2[3].goto(223,80)

        #Second Row
        self.block1[7].goto(-218, 38)
        self.block1[8].goto(-166, 38)
        self.block1[9].goto(-52, 38)
        self.block1[10].goto(0, 38)
        self.block1[11].goto(52, 38)
        self.block1[12].goto(104, 38)
        self.block1[13].goto(218, 38)

        self.block2[4].goto(-275, 38)
        self.block2[5].goto(-109, 38)
        self.block2[6].goto(161, 38)
        self.block2[7].goto(275, 38)

        # Third row
        self.block1[14].goto(-280, -4)
        self.block1[15].goto(-228, -4)
        self.block1[16].goto(-114, -4)
        self.block1[17].goto(0, -4)
        self.block1[18].goto(52, -4)
        self.block1[19].goto(166, -4)
        self.block1[20].goto(280, -4)

        self.block2[8].goto(-171, -4)
        self.block2[9].goto(-57, -4)
        self.block2[10].goto(109, -4)
        self.block2[11].goto(223, -4)

        # Fourth row
        self.block1[21].goto(-218, -46)
        self.block1[22].goto(-104, -46)
        self.block1[23].goto(-52, -46)
        self.block1[24].goto(62, -46)
        self.block1[25].goto(176, -46)
        self.block1[26].goto(228, -46)
        self.block1[27].goto(280, -46)

        self.block2[12].goto(-275, -46)
        self.block2[13].goto(-161, -46)
        self.block2[14].goto(5, -46)
        self.block2[15].goto(119, -46)